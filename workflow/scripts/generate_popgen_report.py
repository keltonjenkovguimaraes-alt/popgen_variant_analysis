import sys, os, base64

pi_file = sys.argv[1]
taj_file = sys.argv[2]
tree_file = sys.argv[3]
div_plot = sys.argv[4]
taj_plot = sys.argv[5]
output = sys.argv[6]
sample = sys.argv[7]

def embed_image(path):
if os.path.exists(path):
with open(path, 'rb') as f:
return base64.b64encode(f.read()).decode()
return ""

div_b64 = embed_image(div_plot)
taj_b64 = embed_image(taj_plot)

Quick stats
pis = []
with open(pi_file) as f:
for line in f:
if not line.startswith('CHROM') and line.strip():
p = line.strip().split()
if len(p) >= 5: pis.append(float(p[4]))

dvals = []
with open(taj_file) as f:
for line in f:
if not line.startswith('CHROM') and line.strip():
p = line.strip().split()
if len(p) >= 4: dvals.append(float(p[3]))

mean_pi = sum(pis)/len(pis) if pis else 0
mean_tajd = sum(dvals)/len(dvals) if dvals else 0
n_windows = len(pis)

html = f"""<!DOCTYPE html>

<html><head><meta charset="UTF-8"><title>PopGen Report - {sample}</title> <style> body{{font-family:Arial;margin:40px;color:#333;max-width:1200px}} h1{{color:#2c3e50;border-bottom:3px solid #3498db;padding-bottom:10px}} .stat-box{{display:inline-block;margin:10px;padding:15px;border-radius:8px;background:linear-gradient(135deg,#667eea,#764ba2);color:white;min-width:140px;text-align:center}} .stat-value{{font-size:24px;font-weight:bold}} img{{max-width:100%;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,0.1);margin:20px 0}} .footer{{margin-top:50px;border-top:1px solid #ddd;padding-top:20px;text-align:center;color:#999}} </style></head><body> <div style="background:linear-gradient(135deg,#667eea,#764ba2);color:white;padding:15px 25px;border-radius:10px;margin-bottom:30px"> <h1 style="color:white;border:none">🧬 Population Genetics Analysis</h1> <p><strong>Sample:</strong> {sample} | <strong>Analyst:</strong> Kelton Guimaraes</p> </div><h2>Summary Statistics</h2> <div class="stat-box"><div class="stat-value">{mean_pi:.6f}</div><div>Mean π</div></div> <div class="stat-box"><div class="stat-value">{mean_tajd:.3f}</div><div>Mean Tajima's D</div></div> <div class="stat-box"><div class="stat-value">{n_windows:,}</div><div>Windows (10kb)</div></div><h2>Nucleotide Diversity (π)</h2> <p>π measures average pairwise differences. Higher values indicate greater genetic diversity.</p> <img src="data:image/png;base64,{div_b64}"><h2>Tajima's D</h2> <p>D>0 suggests balancing selection or population contraction. D<0 suggests purifying selection or population expansion.</p> <img src="data:image/png;base64,{taj_b64}"><h2>Interpretation</h2> <table><tr><th>Metric</th><th>Value</th><th>Interpretation</th></tr> <tr><td>Mean π</td><td>{mean_pi:.6f}</td><td>{'High diversity' if mean_pi>0.001 else 'Moderate diversity'}</td></tr> <tr><td>Mean Tajima's D</td><td>{mean_tajd:.3f}</td><td>{'Balancing selection signal' if mean_tajd>0 else 'Purifying selection signal' if mean_tajd<0 else 'Neutral'}</td></tr> </table><div class="footer"><p><strong>Kelton Guimaraes</strong> | Population Genetics Analysis v1.0</p></div> </body></html>"""
with open(output, 'w') as f:
f.write(html)
print(f"Report saved to {output} ({len(html)/1024:.0f} KB)")
