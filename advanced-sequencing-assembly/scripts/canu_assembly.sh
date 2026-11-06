#!/bin/bash
# Script for Canu (second) Assembly 
# Burak Bakan, 20 Jan 2026

# Crescent2 script
# Note: this script should be run on a compute node
# qsub canu_assembly.sh

# PBS directives
#---------------

#PBS -N long_canu_assembly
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
working_folder="/path/to/home/Advanced_Sequencing_Assignment/Canu_long_assembly"
cd "${working_folder}"

# Fastq  file names
fastq="/path/to/home/Advanced_Sequencing_Assignment/Data_for_Assignment/HS7_pacbioData.fastq.gz"
container="/path/to/home/gamod/gamod.simg"

ls -lh "$container" "$fastq"
echo ""

# Run job in singularity container (this is an example, change it if needed!)
singularity exec "$container" bash -lc "/usr/local/bin/canu -correct useGrid=false -p qsb -d canu_correct genomeSize=5m -pacbio-raw ${fastq}"

singularity exec "$container" bash -lc "/usr/local/bin/canu useGrid=false -p qsbR -d canu_assembly_relaxed genomeSize=5m correctedErrorRate=0.25 stopOnLowCoverage=5 -pacbio-corrected $working_folder/canu_correct/qsb.correctedReads.fasta.gz"

# Completion message
echo "Assembly Done"
date

## Tidy up
## =========================
rm $PBS_O_WORKDIR/$PBS_JOBID