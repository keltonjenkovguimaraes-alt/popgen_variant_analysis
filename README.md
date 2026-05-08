#Population Genetics from Variant Calls
A Snakemake pipeline for population genetics analyses directly from VCF files. Computes nucleotide diversity Tajima's D, FST, linkage disequilibrium, and builds phylogenetics trees - all from variant call data.
## Analyses
| Analysis | Tool | What It Reveals |
|----------|------|-----------------|
| **Phylogenetic Tree** | IQ-TREE | Evolutionary relationships |
| **Nucleotide Diversity (π)** | vcftools | Genetic diversity across genome |
| **Tajima's D** | vcftools | Selection signatures |
| **FST** | vcftools | Population differentiation |
| **Linkage Disequilibrium** | PopLDdecay | Recombination patterns |

## Quick Start
```bash
git clone https://github.com/keltonjenkovguimaraes-alt/popgen_variant_analysis.git
cd popgen_variant_analysis
conda env create -f workflow/envs/environment.yaml
conda activate popgen

snakemake -s workflow/Snakefile --cores 8 all
Input
File	Format	Description
VCF	.vcf.gz	Filtered variant calls
Reference	.fasta	Reference genome
Author
Kelton Guimaraes — Implementation & Analysis

Citation
Gunasekaran et al. (2024) for variant calling methodology
