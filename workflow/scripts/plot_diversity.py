import sys, os, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

pi_file = sys.argv[1]
output = sys.argv[2]

chroms, starts, pis = [], [], []
with open(pi_file) as f:
for line in f:
if line.startswith('CHROM'): continue
p = line.strip().split()
if len(p) >= 5:
chroms.append(p[0].replace('NC_0320','Chr'))
starts.append(int(p[1]))
pis.append(float(p[4]))

unique_chroms = sorted(set(chroms), key=lambda x: chroms.index(x))
fig, axes = plt.subplots(len(unique_chroms), 1, figsize=(12, 2*len(unique_chroms)), sharex=True)
if len(unique_chroms) == 1: axes = [axes]

for ax, chrom in zip(axes, unique_chroms):
idx = [i for i,c in enumerate(chroms) if c==chrom]
x = [starts[i]/1e6 for i in idx]
y = [pis[i] for i in idx]
ax.plot(x, y, 'o-', markersize=3, color='steelblue', alpha=0.7)
ax.set_ylabel(chrom, fontsize=8)
ax.axhline(y=np.mean(y), color='red', linestyle='--', alpha=0.5)

axes[-1].set_xlabel('Position (Mb)')
fig.suptitle('Nucleotide Diversity (π) Across Genome', fontweight='bold')
plt.tight_layout()
plt.savefig(output, dpi=150)
plt.close()
print(f"Saved diversity plot to {output}")
