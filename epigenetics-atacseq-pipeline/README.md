# ATAC-seq Epigenetics Pipeline

Numbered PBS/shell and R scripts covering a full ATAC-seq analysis plus integration with ChIP-seq and RNA-seq:

1. `s01`-`s05`: QC and preprocessing, Bowtie2 alignment (GRCh38), BAM filtering (samtools, MAPQ 20), deduplication, final BAMs
2. `s06`-`s08`: bigWig tracks (deepTools), peak calling (MACS2), coverage over peaks
3. `s09`-`s13`: differential peaks (R), summits, heatmaps, nearest differential genes, motif analysis (HOMER)
4. `s14`-`s15`: integration of ATAC-seq with ChIP-seq and with RNA-seq

`results/` has the joint ATAC/ChIP-seq figure and the HOMER motif reports. Scripts used university HPC modules and placeholder paths; raw reads and genome indices are not included.
