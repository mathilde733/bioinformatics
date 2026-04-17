#!/bin/bash

#SBATCH --mail-type=none
#SBATCH --job-name="fastqc_1"
#SBATCH --nodes=1
#SBATCH --cpus-per-task=12
#SBATCH --time=12:00:00
#SBATCH --mem=32G
#SBATCH --ntasks=1
#SBATCH --partition=pibu_el8

source /data/users/lfalquet/SBC07107_24/scripts/module.sh

#ln -s /data/users/lfalquet/SBC07107_24/YEAST/reference/R64-1-1.112.fa R64-1-1.112.fa 
#ln -s /data/users/lfalquet/SBC07107_24/YEAST/reference/R64-1-1.112.gtf R64-1-1.112.gtf 
#ln -s /data/users/mjacquey/bwa/*.bam .

#bcftools mpileup -Ou --threads 8 -f R64-1-1.112.fa A2c1.bam | bcftools call -vc -Oz --threads 8 -o A2c1.vcf.gz
#bcftools mpileup -Ou --threads 8 -f R64-1-1.112.fa E17c2.bam | bcftools call -vc -Oz --threads 8 -o E17c2.vcf.gz
#bcftools mpileup -Ou --threads 8 -f R64-1-1.112.fa H33c1.bam | bcftools call -vc -Oz --threads 8 -o H33c1.vcf.gz
#bcftools mpileup -Ou --threads 8 -f R64-1-1.112.fa L51c1.bam | bcftools call -vc -Oz --threads 8 -o L51c1.vcf.gz

#tabix A2c1.vcf.gz
#tabix E17c2.vcf.gz
#tabix H33c1.vcf.gz
#tabix L51c1.vcf.gz

bcftools merge -O v `ls *.vcf.gz` > strains_all.vcf