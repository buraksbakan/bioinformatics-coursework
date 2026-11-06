# Genome Assembly: Short-read, Long-read and Hybrid

PBS job scripts for assembling the same genome with IDBA (short reads, followed by GapCloser), Canu (PacBio long reads) and MaSuRCA (hybrid, with Pilon polishing), compared with QUAST and k-mer profiles.

- `scripts/`: `idba_assembly.sh`, `canu_assembly.sh`, `masurca_assembly.sh`, `masurca_config.sh`
- `figures/`: corrected assembly plots, GNX stats, k-mer plots
- `report/`: written report

Scripts were run on a university HPC (module names and paths are placeholders). Raw reads and assemblies are not included.
