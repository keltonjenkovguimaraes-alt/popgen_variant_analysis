#!/usr/bin/env python3
"""Plot nucleotide diversity across chromosomes"""
import sys, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

pi_file = sys.argv[1]
output = sys.argv[2]

chroms, starts, pis = [], [], []
with open(pi_file) as f:
    for line in f:
        if line.startswith('CHROM'):
            continue
        p = line.strip().split()
        if len(p) >= 5:
            chroms.append(p[0].replace('NC_0320', 'Chr'))
            starts.append(int(p[1]))
            pis.append(float(p[4]))

if not chroms:
    print("No data found in pi file")
    sys.exit(1)

unique_chroms = sorted(set(chroms), key=lambda x: chroms.index(x))
colors = plt.cm.Set3(np.linspace(0, 1, len(unique_chroms)))

fig, axes = plt.subplots(len(unique_chroms), 1, figsize=(14, 2.5*len(unique_chroms)), sharex=True)
if len(unique_chroms) == 1:
    axes = [axes]

fig.suptitle('Nucleotide Diversity (π) Across the Genome\n10kb Sliding Windows', 
             fontsize=16, fontweight='bold', y=0.995)

for ax, chrom, color in zip(axes, unique_chroms, colors):
    idx = [i for i, c in enumerate(chroms) if c == chrom]
    x = [starts[i] / 1e6 for i in idx]
    y = [pis[i] for i in idx]
    mean_y = np.mean(y)
    
    ax.fill_between(x, 0, y, color=color, alpha=0.3)
    ax.plot(x, y, '-', color=color, linewidth=1.5, alpha=0.9)
    ax.axhline(y=mean_y, color='red', linestyle='--', linewidth=1, alpha=0.7, 
               label=f'Mean π = {mean_y:.6f}')
    ax.set_ylabel(f'{chrom}\nπ', fontsize=9, fontweight='bold')
    ax.legend(loc='upper right', fontsize=8)
    ax.grid(axis='y', alpha=0.3)

axes[-1].set_xlabel('Genomic Position (Mb)', fontsize=12)
plt.tight_layout()
plt.savefig(output, dpi=200, bbox_inches='tight', facecolor='white')
plt.close()
print(f"✓ Diversity plot saved to {output}")
