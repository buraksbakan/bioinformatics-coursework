# Bioinformatics Coursework Portfolio

Selected individual assignments from my MSc in Bioinformatics. Each folder is self-contained, with code, a short README (problem, approach, how to run) and, where included, my written report.

| Project | Skills | Languages / tools |
|---|---|---|
| [python-bcftools-stats-parser](python-bcftools-stats-parser) | CLI design, parsing, plotting, modular code | Python, argparse, matplotlib |
| [java-gene-annotation-visualiser](java-gene-annotation-visualiser) | OOP, file parsers, desktop GUI | Java, Swing |
| [r-statistics-eda](r-statistics-eda) | EDA, ANOVA, PCA, k-means, reproducible reports | R, R Markdown, ggplot2 |
| [ml-metabolomics](ml-metabolomics) | Time-series features, classification, model comparison | R, Python, scikit-learn, catch22 |
| [data-integration-variant-database](data-integration-variant-database) | Relational schema, VCF ingestion, REST API | SQLite, Node.js, Express |
| [advanced-sequencing-assembly](advanced-sequencing-assembly) | Short-read, long-read and hybrid assembly, QC | IDBA, Canu, MaSuRCA, QUAST, HPC (PBS) |
| [ngs-rnaseq-pipeline](ngs-rnaseq-pipeline) | RNA-seq alignment, counting, DE analysis, variant calling | FastQC, STAR, HTSeq, DESeq2, GATK |
| [metagenomics-qiime2-pipeline](metagenomics-qiime2-pipeline) | 16S amplicon analysis, diversity metrics | QIIME 2, DADA2, HPC (PBS) |
| [epigenetics-atacseq-pipeline](epigenetics-atacseq-pipeline) | ATAC-seq processing, differential peaks, motifs, multi-omics integration | Bowtie2, samtools, MACS-style peak calling, HOMER, R |
| [proteomics-structure-analysis](proteomics-structure-analysis) | Protein-ligand interaction and structure analysis | Structure visualisation tools |

## Notes
- Large raw data, binaries and course-provided material are not included; each README says what is needed to rerun.
- HPC scripts use placeholder paths (`/path/to/...`); adjust before running.
- Cluster-specific module names reflect the university HPC environment at the time.
