#!/bin/bash

#SBATCH --mail-type=none
#SBATCH --job-name="fastqc_1"
#SBATCH --nodes=1
#SBATCH --cpus-per-task=12
#SBATCH --time=00:30:00
#SBATCH --mem=32G
#SBATCH --ntasks=1
#SBATCH --partition=pibu_el8

sbatch asmdoitall.slurm groupB bc2060