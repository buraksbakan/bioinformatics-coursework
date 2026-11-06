# Clear workspace
rm(list=ls())
graphics.off()
setwd("~/Desktop/Assignments")

library(tidyverse)
library(caret)
library(mixOmics)
library(ggplot2)
library(limma)

#Loading the samples
dca_y1 <- read.table("DCA_Year1.csv", sep=",", header=T, row.names=1)
dca_y2 <- read.table("DCA_Year2.csv", sep=",", header=T, row.names=1)
ca_y2 <- read.table("CA_Year2.csv",  sep=",", header=T, row.names=1)

#Setting facors
dca_y1[,1] <- factor(dca_y1[,1]) # Storage.Week
dca_y1[,2] <- factor(dca_y1[,2], levels=c("Early","Mid","Late"))# Ripening.Stage

dca_y2[,1] <- factor(dca_y2[,1])
dca_y2[,2] <- factor(dca_y2[,2], levels=c("Early","Mid","Late"))

#Fixing column name
colnames(dca_y1)[colnames(dca_y1) == "X7OH.ABA"] <- "X7.OH.ABA"

#Keeping only the non-meta 
X_y1 <- dca_y1[, 3:ncol(dca_y1)]
X_y2 <- dca_y2[, 3:ncol(dca_y2)]

#Binding two datasets
X_all <- rbind(X_y1, X_y2)

batch <- factor(c(rep("Year1", nrow(X_y1)), rep("Year2", nrow(X_y2))))
week_all <- factor(c(as.character(dca_y1[,1]), as.character(dca_y2[,1])))
stage_all <- factor(c(as.character(dca_y1[,2]), as.character(dca_y2[,2])),
                    levels=c("Early","Mid","Late"))

#Order for better visual in graphs
week_all <- factor(as.numeric(as.character(week_all)),
                   levels = sort(unique(as.numeric(as.character(week_all)))))

#Auto scaling
pp_sc <- preProcess(X_all, method=c("center","scale"))
X_sc <- predict(pp_sc, X_all)

#Remove Missing values
keep_sc <- complete.cases(X_sc)
X_sc2 <- X_sc[keep_sc, ]
batch_sc <- batch[keep_sc]
week_sc <- week_all[keep_sc]
stage_sc <- stage_all[keep_sc]


pca_sc <- pca(X_sc2, ncomp=6, scale=F)

plotIndiv(pca_sc, group=batch_sc, legend=T, ind.names=F, point.size=3,
          style="ggplot2", title="Autoscaled: Year1 vs Year2") 
   
plotIndiv(pca_sc, group=week_sc, legend=T, ind.names=F, point.size=3,
          style="ggplot2", title="Autoscaled: storage week") 

plotIndiv(pca_sc, group=stage_sc, legend=T, ind.names=F, point.size=3,
          style="ggplot2", title="Autoscaled: ripening stage") 

#No auto-scaling

X_raw <- X_all
keep_raw <- complete.cases(X_raw)

X_raw2 <- X_raw[keep_raw, ]
batch_raw <- batch[keep_raw]
week_raw <- week_all[keep_raw]
stage_raw <- stage_all[keep_raw]

pca_raw <- pca(X_raw2, ncomp=6, scale=F)

plotIndiv(pca_raw, group=batch_raw, legend=T, ind.names=F, point.size=3,
          style="ggplot2", title="Non-Scaled: Year1 vs Year2") 

plotIndiv(pca_raw, group=week_raw, legend=T, ind.names=F, point.size=3,
          style="ggplot2", title="Non-Scaled: storage week") 

plotIndiv(pca_raw, group=stage_raw, legend=T, ind.names=F, point.size=3,
          style="ggplot2", title="Non-Scaled: ripening stage") 

#Building PLS-DA model on scaled
pls_stage <- plsda(X_sc2, stage_sc, ncomp = 5)

plotIndiv(pls_stage, comp = c(1,2), group = stage_sc, ind.names = F,
          legend = T, ellipse = T, title = "PLS-DA: Ripening Stage")

#Final PLS-DA model ncomp chosen from pleateu 
pls_stage_final <- plsda(X_sc2, stage_sc, ncomp = 5)

set.seed(220900)

perf_stage5 <- perf(pls_stage_final, validation = "Mfold", folds = 5, nrepeat = 10)

pred_arr <- perf_stage5$class$centroids.dist
pred_mat <- pred_arr[, , 5]

pred_final <- apply(pred_mat, 1, function(x) {
  names(sort(table(x), decreasing = T))[1]
})

pred_final <- factor(pred_final, levels = levels(stage_sc))
stage_sc_factor <- factor(stage_sc,  levels = levels(stage_sc))

confusionMatrix(pred_final, stage_sc_factor)

#VIP scores
vip_stage <- vip(pls_stage_final)

head(sort(vip_stage[, 1], decreasing = T))

#Batch correction

keep_bc <- complete.cases(X_all)              
X_bc_in <- as.matrix(X_all[keep_bc, ])        
batch_bc <- batch[keep_bc]                    
stage_bc <- stage_all[keep_bc]               

design_stage <- model.matrix(~ stage_bc)      

X_bc_out <- t(removeBatchEffect(t(X_bc_in),
                                batch  = batch_bc,
                                design = design_stage))

#Autoscaling after batch correction
pp_bc <- preProcess(X_bc_out, method = c("center", "scale"))  
X_bc_sc <- predict(pp_bc, X_bc_out)                           

#Before after batch correcection
pca_before <- pca(X_bc_in,  ncomp = 6, scale = F)         
pca_after <- pca(X_bc_sc,  ncomp = 6, scale = F)         

#Year separation
plotIndiv(pca_before, group = batch_bc, legend=T, ind.names=F,
          style="ggplot2", title="Before batch correction: Year1 vs Year2")

plotIndiv(pca_after,  group = batch_bc, legend=T, ind.names=F,
          style="ggplot2", title="After batch correction: Year1 vs Year2")

#Ripening stage 
plotIndiv(pca_before, group = stage_bc, legend=T, ind.names=F,
          style="ggplot2", title="Before batch correction: Ripening stage")

plotIndiv(pca_after,  group = stage_bc, legend=T, ind.names=F,
          style="ggplot2", title="After batch correction: Ripening stage")

pls_bc <- plsda(X_bc_sc, stage_bc, ncomp=5)

plotIndiv(pls_bc, comp=c(1,2), group=stage_bc,ind.names = F,
          legend=T, ellipse=T, title="PLS-DA after batch correction")

#All datasets combined PCA
#Set factors for CA Year2
ca_y2[,1] <- factor(ca_y2[,1])
ca_y2[,2] <- factor(ca_y2[,2], levels=c("Early","Mid","Late"))

#Extract predictor variables
X_dca_y1 <- dca_y1[, 3:ncol(dca_y1)]
X_dca_y2 <- dca_y2[, 3:ncol(dca_y2)]
X_ca_y2 <- ca_y2[,  3:ncol(ca_y2)]

#Combine all three groups into a single dataframe
X_combined <- rbind(X_dca_y1, X_dca_y2, X_ca_y2)

#Build metadata vectors for the three-group comparison
group_label <- factor(c(rep("DCA_Y1", nrow(X_dca_y1)),
                        rep("DCA_Y2", nrow(X_dca_y2)),
                        rep("CA_Y2",  nrow(X_ca_y2))))

week_combined <- factor(c(as.character(dca_y1[,1]),
                          as.character(dca_y2[,1]),
                          as.character(ca_y2[,1])))

stage_combined <- factor(c(as.character(dca_y1[,2]),
                           as.character(dca_y2[,2]),
                           as.character(ca_y2[,2])),
                         levels = c("Early","Mid","Late"))

#Order weeks numerically for better visualisation
week_combined <- factor(as.numeric(as.character(week_combined)),
                        levels = sort(unique(as.numeric(as.character(week_combined)))))

#Remove missing values
keep_comb <- complete.cases(X_combined)
X_comb_clean <- X_combined[keep_comb, ]
group_comb <- group_label[keep_comb]
week_comb <- week_combined[keep_comb]
stage_comb <- stage_combined[keep_comb]

#Autoscaling
pp_comb <- preProcess(X_comb_clean, method = c("center","scale"))
X_comb_sc <- predict(pp_comb, X_comb_clean)


#PCA DCA Year1 DCA Year2 CA Year2
pca_comb <- pca(X_comb_sc, ncomp = 6, scale = F)

#Colour by group (DCA_Y1, DCA_Y2, CA_Y2)
plotIndiv(pca_comb, group = group_comb, legend = T, ind.names = F, point.size = 3,
          style = "ggplot2", title = "PCA: DCA Year1 vs DCA Year2 vs CA Year2")

#Colour by storage week
plotIndiv(pca_comb, group = week_comb, legend = T, ind.names = F, point.size = 3,
          style = "ggplot2", title = "Storage Week (DCA Y1 vs DCA Y2 vs CA Y2)")

#Colour by ripening stage
plotIndiv(pca_comb, group = stage_comb, legend = T, ind.names = F, point.size = 3,
          style = "ggplot2", title = "Ripening Stage (DCA Y1 vs DCA Y2 vs CA Y2)")


#PLS-DA n comp chosen for the optimal value
pls_group <- plsda(X_comb_sc, group_comb, ncomp = 3)

plotIndiv(pls_group, comp = c(1,2), group = group_comb, ind.names = F,
          legend = T, ellipse = T,
          title = "PLS-DA: DCA Year1 vs DCA Year2 vs CA Year2")

#Cross-validation to assess performance
set.seed(220900)
perf_group <- perf(pls_group, validation = "Mfold", folds = 5, nrepeat = 10)

plot(perf_group, title = "PLS-DA Performance: DCA Y1 vs DCA Y2 vs CA Y2")

#Confusion matrix from cross-validation predictions
pred_arr_grp <- perf_group$class$centroids.dist
n_comp_avail <- dim(pred_arr_grp)[3]
pred_mat_grp <- pred_arr_grp[, , n_comp_avail]

pred_grp <- apply(pred_mat_grp, 1, function(x) {names(sort(table(x), decreasing = T))[1]})

pred_grp <- factor(pred_grp,   levels = levels(group_comb))
group_combf <- factor(group_comb, levels = levels(group_comb))

confusionMatrix(pred_grp, group_combf)

# VIP scores for three-group discrimination
vip_group <- vip(pls_group)
head(sort(vip_group[,1], decreasing = T))
