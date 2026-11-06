# RNA-seq and Variant Calling Pipeline

End-to-end analysis for a treatment comparison (control, low and high water activity):

1. `1_qc.sub*`: FastQC
2. `2_star_alignment.sub*`: STAR alignment
3. `3_htseq.sub*`: HTSeq read counting
4. `Differential_Expression_Analysis.R`: DESeq2, filtering, variance-stabilising transform, hierarchical clustering
5. `variant_calling.sub*`: GATK HaplotypeCaller / SelectVariants

`report/` has the written report. PBS scripts use placeholder paths; raw reads and count files are not included.
