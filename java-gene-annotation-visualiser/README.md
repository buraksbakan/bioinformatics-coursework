# Gene Annotation Visualiser (Java)

Desktop application that loads a genome FASTA and a GTF annotation, parses them with custom parser classes, and lets the user browse and visualise gene features.

**Classes (`src/geneProperties`):** `FastaParser`, `GtfParser`, `GtfLine`, `DataEntry` (data-entry GUI), `GeneAnnotationMain` (main window).
`docs/` contains the class diagram and user manual.

Build with NetBeans/any JDK (Java 8+), main class `geneProperties.GeneAnnotationMain`. Input FASTA/GTF files are not included.
