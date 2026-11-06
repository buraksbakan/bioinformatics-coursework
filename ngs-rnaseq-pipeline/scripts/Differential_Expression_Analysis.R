if (!require("BiocManager", quietly = TRUE))
  install.packages("BiocManager")
install.packages("VennDiagram")
BiocManager::install("DESeq2")
BiocManager::install("rtracklayer")

library(DESeq2)
library(ggplot2)
library("RColorBrewer")
library(pheatmap)
library(VennDiagram)
library(rtracklayer)
library(gplots)

# setwd("path/to/data")


#Input files by HTSeq
sampleFiles<- c("B009951-htseq-count.txt",
                "B009952-htseq-count.txt",
                "B009953-htseq-count.txt",
                "B50981-htseq-count.txt",
                "B50982-htseq-count.txt",
                "B50983-htseq-count.txt",
                "B50995s1-htseq-count.txt",
                "B50995s2-htseq-count.txt",
                "B50995s3-htseq-count.txt")
#Sample Names #Control #LowActivityWater #HighActivityWater
sampleNames<- c("CT_1", "CT_2", "CT_3",
                "LAW_1", "LAW_2", "LAW_3",
                "HAW_1", "HAW_2", "HAW_3")
#Seeting the condition
sampleCondition<- c("control", "control" , "control",
                    "low_water_activity", "low_water_activity", "low_water_activity",
                    "high_water_activity", "high_water_activity", "high_water_activity")

#Making a table
sampleTable<- data.frame(sampleName = sampleNames, 
                         fileName = sampleFiles,
                         condition = sampleCondition) 
#Setting Treatments 
treatments = c ("control", "low_water_activity", "high_water_activity")

#Forming dataset
ddsHTSeq <- DESeqDataSetFromHTSeqCount(sampleTable = sampleTable,
                                       directory = "/Users/buraksbakan/Desktop/R Plots", 
                                       design = ~ condition)
#Running DESeq analysis
dds <- DESeq(ddsHTSeq)
res <- results(dds)

#Filtering DEG results
res <- subset(res, padj < 0.01 & abs(log2FoldChange) > 1)
res <- res[order(res$padj), ]

#Merge filtered results
resdata <- merge(as.data.frame(res),
as.data.frame(counts(dds, normalized = TRUE)),
by = 'row.names', sort = FALSE)

# Log and Variance Stabilizing Transformation
rld <- rlogTransformation(dds, blind = TRUE)
vsd <- varianceStabilizingTransformation(dds, blind = TRUE)




#VSD used HCA
sampleDists <- dist(t(assay(vsd)))
sampleDistMatrix <- as.matrix(sampleDists)
rownames(sampleDistMatrix) <- paste(vsd$condition)
colnames(sampleDistMatrix) <- NULL
colors <- colorRampPalette(rev(brewer.pal(9,"Blues")))(255)
pheatmap(sampleDistMatrix, clustering_distance_rows = sampleDists, clustering_distance_cols = sampleDists, col = colors)

#RLD used HCA
sampleDists <- dist(t(assay(rld)))
sampleDistMatrix <- as.matrix(sampleDists)
rownames(sampleDistMatrix) <- paste(rld$condition)
colnames(sampleDistMatrix) <- NULL
colors <- colorRampPalette(rev(brewer.pal(9,"Blues")))(255)
pheatmap(sampleDistMatrix, clustering_distance_rows = sampleDists, clustering_distance_cols = sampleDists, col = colors)

#Plotting PCA
pcaData <- plotPCA(vsd, intgroup = "condition", returnData = TRUE)
percentVar <- round(100 * attr(pcaData,"percentVar"))

DESeq2::plotPCA(vsd, intgroup = "condition")


#Heatmap of top 70 genes
select <- order(rowMeans(counts(dds,normalized=T)),
                decreasing=T)[1:70]
col = colorRampPalette(brewer.pal(8, "PiYG"))(70)
x11();heatmap.2(assay(vsd)[select,], scale="row",
                labRow=NULL, labCol=NULL, Colv = T, Rowv = T,
                distfun = dist,
                hclustfun = hclust,
                col=col, trace="none", density.info="none", 
                margins=c(5,5),
                lhei=c(2,7), dendrogram="both",
                srtCol=0,
                key = TRUE,
                keysize = 1.5) 


#Low water activity = aw0.98 vs control
res_low <- results(dds, contrast = c("condition", "low_water_activity", "control"))

#High water activity = aw0.995 vs control
res_high <- results(dds, contrast = c("condition", "high_water_activity", "control"))

#Significant DE genes with strict cutoff
res_low_sig <- subset(res_low, padj < 0.01 & abs(log2FoldChange) > 1)
res_high_sig <- subset(res_high, padj < 0.01 & abs(log2FoldChange) > 1)

#Gene name vectors
deg_low <- rownames(res_low_sig)
deg_high <- rownames(res_high_sig)

#Venn diagram saved as a png due to not being able to open in RStudio
venn.diagram( x = list("Low Water Activity vs Control" = deg_low,
                       "High Water Activity vs Control" = deg_high),
              filename = "Venn_comparison.png",
              fill = c("purple", "yellow"),
              alpha = 0.3)


#Importing annotation
gff <- import("flang_functional_annotation.gff")
gff_df <- as.data.frame(gff)


#Highest Expressed Genes
head(resdata$Row.names[order(resdata$CT_1 + resdata$CT_2 + resdata$CT_3, decreasing = TRUE)], 10)
head(resdata$Row.names[order(resdata$LAW_1 + resdata$LAW_2 + resdata$LAW_3, decreasing = TRUE)], 10)
head(resdata$Row.names[order(resdata$HAW_1 + resdata$HAW_2 + resdata$HAW_3, decreasing = TRUE)], 10)

#Lowest Expressed Genes
head(resdata$Row.names[order(resdata$CT_1 + resdata$CT_2 + resdata$CT_3, decreasing = FALSE)], 10)
head(resdata$Row.names[order(resdata$LAW_1 + resdata$LAW_2 + resdata$LAW_3, decreasing = FALSE)], 10)
head(resdata$Row.names[order(resdata$HAW_1 + resdata$HAW_2 + resdata$HAW_3, decreasing = FALSE)], 10)

