#!/bin/bash
# Metagenomics analysis - FastQC & MultiQC
# Burak Sertac Bakan 29Jan2026

#PBS -N 2_qc_assignment
#PBS -l nodes=1:ncpus=6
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

module load FastQC
module load MultiQC

module avail fastqc
module avail multiqc

# Stop at runtime errors
set -e

# Start message
echo "FastQC & MultiQC"
date
echo ""

# Folders
base_folder="/path/to/home/q_metagenomics"
data_folder="${base_folder}/data" # should exist and contain fastq files

# Go to data folder
cd "${data_folder}"

# List of fastq files in data folder
fastq_files=$(ls *.fastq)

# Run FastQC for all fastq files
fastqc $fastq_files

# Run MultiQC in the current folder
multiqc .

# Completion message
echo "Done"
date
