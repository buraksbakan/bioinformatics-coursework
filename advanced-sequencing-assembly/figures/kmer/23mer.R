dataframe_23 <- read.table("Total_23mer.histo")
plot(dataframe_23[2:60,], type="l")

dataframe_42 <- read.table("Total_42mer.histo")
plot(dataframe_23[2:60,], type="l")

dataframe_63 <- read.table("Total_63mer.histo")
plot(dataframe_23[2:30,], type="l", log="y")

