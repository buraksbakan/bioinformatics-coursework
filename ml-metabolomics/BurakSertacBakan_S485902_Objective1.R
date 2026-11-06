rm(list=ls()); graphics.off()

library(tidyverse)     
library(mlr3)           
library(mlr3tuning)     
library(mlr3viz)
library(paradox)
library(ranger)
library(caret)
library(DynForest)
library(mlr3learners)

setwd("~/Desktop/Assignments") 

#Load datasets
y1 <- read.csv("DCA_Year1.csv", header=TRUE, check.names=FALSE, row.names=1)
y2 <- read.csv("DCA_Year2.csv", header=TRUE, check.names=FALSE, row.names=1)

#Clean column names
colnames(y1) <- trimws(colnames(y1))
colnames(y2) <- trimws(colnames(y2))

colnames(y1)[colnames(y1) == "7OH-ABA"] <- "7-OH-ABA"
colnames(y2)[colnames(y2) == "7OH-ABA"] <- "7-OH-ABA"

colnames(y1) <- make.names(colnames(y1))
colnames(y2) <- make.names(colnames(y2))

#Factors
y1$Storage.Week <- factor(y1$Storage.Week, levels = sort(unique(y1$Storage.Week)))
y1$Ripening.Stage <- factor(y1$Ripening.Stage, levels = c("Early","Mid","Late"))

#Removing extra replicates at week 0 (in dynamic forest it crashes unless data is symetric)
idx <- which(y1$Storage.Week == 0)
if (length(idx) > 12) y1 <- y1[-idx[13:length(idx)], ]

y2$Storage.Week <- factor(y2$Storage.Week, levels = sort(unique(y2$Storage.Week)))
y2$Ripening.Stage <- factor(y2$Ripening.Stage, levels = c("Early","Mid","Late"))

idx <- which(y2$Storage.Week == 0)
if (length(idx) > 12) y2 <- y2[-idx[13:length(idx)], ]

#Features shared 
meta <- c("Storage.Week", "Ripening.Stage")
feats <- intersect(setdiff(names(y1), meta), setdiff(names(y2), meta))

#Objective 1A
run_rf <- function(train, test, target, label = "", initW = 20, horiz = 10, fixed = FALSE,
                   nevals = 20, seed = 123) {
  
  #Sort by storage week
  train <- train[order(as.numeric(as.character(train$Storage.Week))), ]
  test <- test[order(as.numeric(as.character(test$Storage.Week))), ]
  
  #Subset to features and target
  tr_data <- train[, c(feats, target)]
  te_data <- test[, c(feats, target)]
  
  task_tr <- as_task_classif(tr_data, target = target, id = "train")
  task_te <- as_task_classif(te_data, target = target, id = "test")
  
  #Time slice cross-validation
  slices <- createTimeSlices(seq_len(nrow(tr_data)), initialWindow = initW,
                             horizon = horiz, fixedWindow = fixed)
  
  cv <- rsmp("custom")
  cv$instantiate(task_tr, train_sets = slices$train, test_sets = slices$test)
  
  #Random Forest learner with tuning
  mtry_max <- min(12L, max(2L, length(feats)))
  
  lrn_rf <- lrn("classif.ranger", num.trees = to_tune(200, 500), mtry = to_tune(2, mtry_max),
                min.node.size = 2, max.depth = 20, importance  = "impurity")
  
  #AutoTuner with grid search
  at <- AutoTuner$new( learner = lrn_rf, resampling = cv,
    measure = msr("classif.acc"), terminator = trm("evals", n_evals = nevals),
    tuner = tnr("grid_search", resolution = 5, batch_size = 4))
  
  set.seed(seed)
  at$train(task_tr)
  preds <- at$predict(task_te)
  
  #Plot and results
  print(autoplot(preds) + ggtitle(paste("Random Forest:", target), subtitle = label))
  
  print(preds$confusion)
  
  acc <- preds$score(msr("classif.acc"))
  cat("\nAccuracy:", round(acc, 4), "\n")
  
  #Top 5 important features
  imp <- at$learner$model$variable.importance
  cat("\nTop 5 Features:\n")
  print(head(sort(imp, decreasing = TRUE), 5))
  
  invisible(list(model = at, prediction = preds))
}

#Train on Year 1 test on Year 2 and reverse
rf_y1_stage <- run_rf(y1, y2, "Ripening.Stage", label = "Year 1 Trained | Year 2 Tested", seed = 123)
rf_y1_week <- run_rf(y1, y2, "Storage.Week", label = "Year 1 Trained | Year 2 Tested", seed = 123)
rf_y2_stage <- run_rf(y2, y1, "Ripening.Stage", label = "Year 2 Trained | Year 1 Tested", seed = 123)
rf_y2_week <- run_rf(y2, y1, "Storage.Week", label = "Year 2 Trained | Year 1 Tested", seed = 123)

#Objective 1B

make_dyn_data <- function(df, outcome) {
  outcome <- match.arg(outcome, c("Ripening.Stage", "Storage.Week"))
  
  df <- df[order(as.numeric(as.character(df$Storage.Week))), ]
  week <- as.numeric(as.character(df$Storage.Week))
  
  X <- as.data.frame(lapply(df[, feats, drop=FALSE], as.numeric))
  id <- seq_len(nrow(df))
  
  y_vec <- if (outcome == "Ripening.Stage") {
    factor(df$Ripening.Stage, levels = c("Early","Mid","Late"))
  } else {
    factor(df$Storage.Week, levels = levels(df$Storage.Week))
  }
  
  #timeData: id, time,features
  time_df <- cbind.data.frame(id = id, time = week, X)
  
  #Outcome dataframe
  y_df <- data.frame(id = id, y = y_vec)
  colnames(y_df) <- c("id", outcome)
  
  #Mixed effects model formula per feature
  tvm <- setNames(
    lapply(feats, function(v) list(fixed  = as.formula(paste(v, "~ time")),
                                   random = ~ time)), feats)
  
  list(timeData = time_df,
       Y = list(type = "factor", Y = y_df), tvm = tvm)
}

run_dynforest <- function(train, test, outcome, ntree = 200, nodesize = 3,
                          seed = 123, label = "") {
  
  cat(sprintf("DynForest | %s", outcome))
  
  tr <- make_dyn_data(train, outcome)
  te <- make_dyn_data(test, outcome)
  
  cat("Train subjects:", nrow(tr$Y$Y), "\n")
  cat("Test subjects:", nrow(te$Y$Y), "\n")
  
  set.seed(seed)
  
  fit <- dynforest( timeData = tr$timeData, idVar = "id", timeVar = "time",
    timeVarModel = tr$tvm, Y = tr$Y, ntree = ntree, nodesize = nodesize,
    verbose = FALSE)
  
  pred <- predict(fit, timeData = te$timeData, idVar = "id", timeVar = "time")
  
  #Extract predictions and align truth by matched subject IDs
  pred_class <- pred$pred_indiv
  matched_ids <- as.integer(names(pred_class))
  truth <- te$Y$Y[[outcome]][matched_ids]
  
  cat("Predicted:", length(pred_class), "| Truth:", length(truth), "\n")
  
  pred_class <- factor(pred_class, levels = levels(truth))
  
  tbl <- table(Predicted = pred_class, True = truth)
  print(tbl)
  
  acc <- sum(diag(tbl)) / sum(tbl)
  cat("Accuracy:", round(acc, 4), "\n")
  
  # Plot confusion matrix
  print(ggplot(as.data.frame(tbl), aes(True, Predicted, fill = Freq)) +
          geom_tile() + geom_text(aes(label = Freq)) +
          ggtitle(paste("DynForest:", outcome), subtitle = label))
  
  invisible(list(model = fit, prediction = pred))
}

#Train on Year 1, test on Year 2 then reversed
dyn_y1_stage <- run_dynforest(y1, y2, "Ripening.Stage", seed = 123, label = "Year 1 Trained | Year 2 Tested")
dyn_y1_week <- run_dynforest(y1, y2, "Storage.Week", seed = 123, label = "Year 1 Trained | Year 2 Tested")
dyn_y2_stage <- run_dynforest(y2, y1, "Ripening.Stage", seed = 123, label = "Year 2 Trained | Year 1 Tested")
dyn_y2_week <- run_dynforest(y2, y1, "Storage.Week", seed = 123, label = "Year 2 Trained | Year 1 Tested")

