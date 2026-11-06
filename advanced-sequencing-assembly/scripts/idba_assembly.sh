#!/bin/bash
# Script for IDBA (First) Assembly 
# Burak Bakan, 18 Jan 2026

# Crescent2 script
# Note: this script should be run on a compute node
# qsub idba_assembly.sh

# PBS directives
#---------------

#PBS -N short_idba_assembly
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
working_folder="/path/to/home/Advanced_Sequencing_Assignment/IDBA_short_assembly"
cd "${working_folder}"

# Fastq  file names
fastq1="${working_folder}/HS7_R1.fastq.gz.cor.pair_1.fq.gz"
fastq2="${working_folder}/HS7_R2.fastq.gz.cor.pair_2.fq.gz"

container="/path/to/home/gamod/gamod.simg"

mkdir -p gapcloser_reads

zcat $fastq1 > gapcloser_reads/HS7_R1.cor.pair_1.fq
zcat $fastq2 > gapcloser_reads/HS7_R2.cor.pair_2.fq

echo "Fastq files are decompressed for GapCloser step"


ls -lh "$container" "$fastq1" "$fastq2"
echo ""

cat > soapPE_gapcloser.conf <<CONFIG
[LIB]
avg_ins=350
reverse_seq=0
asm_flags=1
rank=1
q1=/path/to/home/Advanced_Sequencing_Assignment/IDBA_short_assembly/gapcloser_reads/HS7_R1.cor.pair_1.fq
q2=/path/to/home/Advanced_Sequencing_Assignment/IDBA_short_assembly/gapcloser_reads/HS7_R2.cor.pair_2.fq
CONFIG


# Run job in singularity container (this is an example, change it if needed!)
# Convert corrected FASTQ pairs into a single PE fasta for IDBA
singularity exec "$container" bash -lc "
  zcat "$fastq1" > HS7_R1.cor.fastq
  zcat "$fastq2" > HS7_R2.cor.fastq
  echo Fastq files are decompressed

  fq2fa --merge HS7_R1.cor.fastq HS7_R2.cor.fastq HS7R1_R2.PE.fasta
  echo Fastq files are converted to a single fasta

  idba -r HS7R1_R2.PE.fasta --mink 20 --maxk 70 --step 7 -o idba_20_70_PE --num_threads $cpus
  echo IDBA assembly between 20kmer and 70kmer values is done

  GapCloser -a idba_20_70_PE/scaffold.fa -b soapPE_gapcloser.conf -o idba_20_70_PE/HS7_scaffold-level-one_gapclosed.fa
  echo GapCloser step is done
"


# Completion message
echo "Assembly and GapCloser Done"
date

## Tidy up
## =========================
rm $PBS_O_WORKDIR/$PBS_JOBID
