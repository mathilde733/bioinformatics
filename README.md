# Suppressor Mutations in the *S. cerevisiae* MAPK Pathway

This project **investigates the genetic basis of filamentous growth in yeast** (*Saccharomyces cerevisiae*). It focuses on identifying suppressor mutations that bypass signaling blocks in the fMAPK pathway, a conserved cascade responsible for the transition from unicellular to pseudohyphal growth.
> Note: Please be aware that not all scripts referenced in the documentation are currently downloaded/hosted in this repository

*Academic Context:* 
- Authors: Aymeric Schmid, Florence Kurz, Ranjan Adhikari, Etienne Diethelm, Mathilde Jacquey.
- Course: Bioinformatics (practical course, in silico)
- Reference: Based on the framework by [Pujari & Cullen (2024)](https://doi.org/10.1093/g3journal/jkae072) regarding the fMAPK pathway regulation.

## Project Overview
When facing nutrient deprivation, *S. cerevisiae* undergoes a morphological shift. This study explores the regulatory mechanisms of this transition through a genetic screen of spontaneous mutants using a FUS1-HIS3 reporter.

The project is structured into two main analytical parts:

---
## Part 1: Genomic Identification & Bioinformatics

This phase focuses on identifying where the "suppressor" mutations occurred within the genome.

- Mutation Mapping: Analysis of whole-genome sequencing data to locate SNPs and indels.

- Target Genes: Identification of mutations in key regulators such as GPA1 (G-protein alpha subunit), DIG1 (negative regulator of Ste12), and STE12 (transcription factor).

### Mechanistic Insight: Determining how these specific mutations allow the pathway to remain active even in the absence of upstream signals.

---
## Part 2: Phenotypic Characterization & Quantitative Analysis

This phase quantifies the biological impact of the identified mutations on yeast fitness and behavior.

- Growth Kinetics: Comparative analysis of growth rates across different mutant strains (e.g., Strains 2, 8, 11, 22) versus Wild-Type (WT).

- Statistical Validation: Implementation of ANOVA and Tukey HSD tests in R to confirm the significance of growth differences.

- Invasive Growth Assays: Qualitative and quantitative assessment of the "wash-off" phenotype to measure substrate invasion.

## Tech Stack & Methodology

- Language: R
- Libraries: ggplot2 (Visualization), dplyr (Data Wrangling), stats (Statistical Modeling).
- Experimental Techniques: Whole-Genome Sequencing (WGS), Microplate growth assays, Agar-based filamentation assays.

---
## Key Findings

- Specific Suppressors: Mutations in GPA1 and DIG1 were found to effectively "suppress" the loss of upstream signaling components.
- Growth Trade-offs: Quantitative analysis revealed that while some mutations restore filamentous growth, they may alter the doubling time or final biomass (carrying capacity) in specific media conditions.

## References
1. **Pujari, S. & Cullen, P. J.** (2024). [Regulation of the filamentous growth MAPK pathway in *Saccharomyces cerevisiae*](https://doi.org/10.1016/j.jmb.2023.168345). *Journal of Molecular Biology*. (Primary framework for the suppressor mutation screen).
2. **Cullen, P. J. & Sprague, G. F.** (2012). [The Regulation of Filamentous Growth in Yeast](https://doi.org/10.1534/genetics.111.127456). *Genetics*, 190(1), 23–49.

