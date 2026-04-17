#!/bin/bash
#SBATCH --cpus-per-task=8
#SBATCH --mem=100G
#SBATCH --time=12:00:00
#SBATCH --job-name=hifiasm
#SBATCH --mail-type=FAIL
#SBATCH --partition=pibu_el8
#---------------------------------------------------------------

GROUP=$1
STRAIN=$2
#-- 0 -- setup 
workdir=/data/users/mjacquey/assembly_project/groupB
barcode=${STRAIN}
outdir=${workdir}/hifi_asm/${barcode}
mkdir -p ${outdir}

# load module
module load hifiasm/0.16.1-GCCcore-10.3.0

hifiasm -o ${outdir}/${barcode} -t 8 ${workdir}/${barcode}_clean.fastq.gz
perl -ane 'if ($F[0]eq"S") { print ">".$F[1]."\n".$F[2]."\n"}' ${outdir}/${barcode}.bp.p_ctg.gfa > ${outdir}/${barcode}.p_ctg.fa
