# Gene Annotation Visualiser (Java)

Desktop application that loads a genome FASTA and a GTF/GFF annotation, parses them with custom parser classes, shows both in the GUI, computes basic FASTA statistics (length, GC content) and lets the user highlight exons from the annotation table.

**Classes (`src/geneProperties`):** `FastaParser`, `GtfParser`, `GtfLine`, `DataEntry` (main GUI), `GeneAnnotationMain`.
`docs/Report_and_User_Manual.pdf` contains the application report, discussion and user manual with screenshots.

Build with NetBeans/any JDK (Java 8+), main class `geneProperties.GeneAnnotationMain`. Input FASTA/GTF files are not included.
