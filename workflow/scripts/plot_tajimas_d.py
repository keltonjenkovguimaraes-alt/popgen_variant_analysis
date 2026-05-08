#!/usr/bin/env python3
"""Plot Tajima's D across chromosomes"""
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

taj_file = sys.argv[1]
output = sys.argv[2]

chroms, starts, dvals = [], [], []
with open(taj_file) as f:
    for line in f:
        if line.startswith('CHROM'):
            continue
        p = line.strip().split()
        if len(p) >= 4:
            chroms.append(p[0].replace('NC_0320', 'Chr'))
            starts.append(int(p[1]))
            dvals.append(float(p[3]))

if not chroms:
    print("No data found in Tajima's D file")
    sys.exit(1)

unique_chroms = sorted(set(chroms), key=lambda x: chroms.index(x))

fig, axes = plt.subplots(len(unique_chroms), 1, figsize=(14, 2.5*len(unique_chroms)), sharex=True)
if len(unique_chroms) == 1:
    axes = [axes]

fig.suptitle("Tajima's D Across the Genome\n(D > 0: Balancing Selection | D < 0: Purifying Selection | D ≈ 0: Neutral)", 
             fontsize=16, fontweight='bold', y=0.995)

for ax, chrom in zip(axes, unique_chroms):
    idx = [i for i, c in enumerate(chroms) if c == chrom]
    x = [starts[i] / 1e6 for i in idx]
    y = [dvals[i] for i in idx]
    mean_d = np.mean(y)
    
    # Color based on positive or negative
    colors = ['#e74c3c' if val < 0 else '#2ecc71' for val in y]
    ax.bar(x, y, width=(max(x)-min(x))/len(x)*0.8, color=colors, alpha=0.6, edgecolor='none')
    ax.axhline(y=0, color='black', linewidth=1.5, alpha=0.5)
    ax.axhline(y=mean_d, color='blue', linestyle='--', linewidth=1, alpha=0.7,
               label=f'Mean D = {mean_d:.3f}')
    ax.set_ylabel(f'{chrom}\nD', fontsize=9, fontweight='bold')
    ax.legend(loc='upper right', fontsize=8)
    ax.grid(axis='y', alpha=0.3)

axes[-1].set_xlabel('Genomic Position (Mb)', fontsize=12)
plt.tight_layout()
plt.savefig(output, dpi=200, bbox_inches='tight', facecolor='white')
plt.close()
print(f"✓ Tajima's D plot saved to {output}")
