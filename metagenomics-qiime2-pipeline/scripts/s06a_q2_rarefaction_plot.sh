#!/bin/bash
# Metagenomics analysis - QIIME2 - Rarefaction plot
# Burak Sertac Bakan 31Jan2026

#PBS -N 6_q2_rarefaction_plot_assignment
#PBS -l nodes=1:ncpus=12
#PBS -l walltime=00:30:00
#PBS -q half_hour
#PBS -m abe
#PBS -M YOUR_EMAIL

# PBS directives and code that you should not change
#===================================================
#PBS -j oe
#PBS -v "CUDA_VISIBLE_DEVICES="
#PBS -W sandbox=PRIVATE
#PBS -k n
ln -s $PWD $PBS_O_WORKDIR/$PBS_JOBID
## Change to working directory
cd $PBS_O_WORKDIR
## Calculate number of CPUs and GPUs
export cpus=`cat $PBS_NODEFILE | wc -l`
## Load production modules
module use /apps2/modules/all

module load QIIME2/2022.8

module avail qiime2

# Stop at runtime errors
set -e

# Start message
echo "QIIME2: Rarefaction plot"
date
echo ""

# Folders
base_folder="/path/to/home/q_metagenomics"
results_folder="${base_folder}/results"

# Alpha rarefaction
# Max-depth based on max non-chimeric reads in s04_stats_dada2.qzv
# Download csv from qiime2view to get exact numeric rarefaction thresholds
qiime diversity alpha-rarefaction \
--i-table "${results_folder}/s04_table_dada2.qza" \
--i-phylogeny "${results_folder}/s05_rooted_tree.qza" \
--p-max-depth 32563 \
--m-metadata-file "${base_folder}/samples.txt" \
--o-visualization "${results_folder}/s06a_alpha_rarefaction.qzv" 

# Completion message
echo ""
echo "Done"
date
