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

SNPEFF=/data/users/lfalquet/SBC07107_24/scripts/snpEff

#java -Xmx4g -jar ${SNPEFF}/snpEff.jar download R64-1-1.105
#java -Xmx20g -jar ${SNPEFF}/snpEff.jar -no-upstream -no-downstream R64-1-1.105 strains_all.vcf > strains_all_annot.vcf

#cat strains_all_annot.vcf | java -jar ${SNPEFF}/SnpSift.jar filter "(( ANN[*].EFFECT != 'synonymous_variant') & ( ANN[*].EFFECT != 'intergenic_region'))" > strains_all_coding.vcf

#cat strains_all_coding.vcf | java -jar ${SNPEFF}/SnpSift.jar filter "((countVariant() < 3))" > strains_all_coding_max2.vcf

perl -pe 's/;ANN=/;\tANN=/g' strains_all_coding_max2.vcf > strains_all_coding_max2_forexcel.vcf 
perl -i -pe 's/FORMAT\t/FORMAT\t\t/' strains_all_coding_max2_forexcel.vcf
