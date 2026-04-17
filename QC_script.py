#!/bin/bash

#SBATCH --mail-type=none
#SBATCH --job-name="fastqc_1"
#SBATCH --nodes=1
#SBATCH --cpus-per-task=12
#SBATCH --time=00:20:00
#SBATCH --mem=32G
#SBATCH --ntasks=1
#SBATCH --partition=pibu_el8

source /data/users/lfalquet/SBC07107_24/scripts/module.sh

for XX in bc0051 bc2044 bc2045 bc2060 bc2073
do 
    fastqc -t 4 /data/users/mjacquey/assembly_project/groupB/${XX}.fastq.gz 
done