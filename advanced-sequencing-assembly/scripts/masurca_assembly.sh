#!/bin/bash
# Script for MASURCA (third) Assembly 
# Burak Bakan, 20 Jan 2026

# Crescent2 script
# Note: this script should be run on a compute node
# qsub masurca_hybrid_assembly.sh

# PBS directives
#---------------

#PBS -N hybrid_masurca_assembly
#PBS -l nodes=1:ncpus=4
#PBS -l walltime=03:00:00
#PBS -q three_hour
#PBS -m abe
#PBS -M YOUR_EMAIL

#===============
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
module use /apps/modules/all
## =============

# --- Your code starts here --- #

# Stop at runtime errors
set -e

# Start message 
echo "Started first assembly"
date
echo ""

# Load required modules
module load Singularity/3.11.0-1-system
singularity --version

# Working folder
working_folder="/path/to/home/Advanced_Sequencing_Assignment/MaSuRCA_hybrid_assembly"
cd "${working_folder}"

# Fastq  file names
container="/path/to/home/gamod/gamod.simg"

ls -lh "$container"
echo ""

# Run job in singularity container (this is an example, change it if needed!)
singularity exec "$container" bash -lc "export PATH=$PATH:./"

singularity exec "$container" bash -lc "/MaSuRCA-3.2.7/bin/masurca masurca_config"

singularity exec "$container" bash -lc "./assemble.sh"

# Completion message
echo "Assembly Done"
date

## Tidy up
## =========================
rm $PBS_O_WORKDIR/$PBS_JOBID