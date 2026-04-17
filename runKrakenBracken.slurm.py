#!/bin/bash

#SBATCH --mail-type=fail
#SBATCH --job-name="kraken2"
#SBATCH --nodes=1
#SBATCH --cpus-per-task=8
#SBATCH --time=2:59:00
#SBATCH --mem=30G
#SBATCH --partition=pcoursea

source /data/users/lfalquet/SBC07107_24/scripts/module.sh

GROUP=$1
BC=$2
FILEPATH=/data/users/mjacquey/assembly_project/groupB
cd ${FILEPATH}

KRAKEN2_DB_PATH=/data/users/lfalquet/SOFTS/minikraken_8GB_20200312

module add Kraken2/2.1.2-gompi-2021a   
module add Python/3.9.5-GCCcore-10.3.0 

#kraken2
kraken2 --threads 8 --db ${KRAKEN2_DB_PATH}  ${BC}.fastq.gz --report kraken2_${BC}.report --confidence 0.01 > kraken2_${BC}.output 

#bracken restimation:
bracken -d ${KRAKEN2_DB_PATH} -i kraken2_${BC}.report -o kraken2_${BC}.braken -r 100  -l 'S' -t 1
