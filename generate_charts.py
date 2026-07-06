# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Try to use Chinese font
try:
    plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
    plt.rcParams['axes.unicode_minus'] = False
except:
    pass

chart_dir = 'charts'
os.makedirs(chart_dir, exist_ok=True)

# ==================== Figure 2.1 - Overall Outcomes ====================
fig, ax = plt.subplots(figsize=(6, 4))
categories = ['Advanced', 'Big', 'Base']
green = [45, 75, 88]
yellow = [20, 15, 8]
red = [35, 10, 4]

x = np.arange(len(categories))
width = 0.25

bars1 = ax.bar(x - width, green, width, label='Green (Victory)', color='#2d5016')
bars2 = ax.bar(x, yellow, width, label='Yellow (Holding)', color='#b8b800')
bars3 = ax.bar(x + width, red, width, label='Red (Defeat)', color='#cc3333')

ax.set_ylabel('Percentage')
ax.set_title('Figure 2.1 - Overall Outcomes')
ax.set_xticks(x)
ax.set_xticklabels(categories)
ax.legend()
ax.set_ylim(0, 100)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{chart_dir}/fig2_1.png', dpi=150)
plt.close()

# ==================== Figure 3.1 - Effects of Reductions in ROCAF Sortie Rates ====================
fig, ax = plt.subplots(figsize=(6, 4))
sortie_rates = ['100%', '75%', '50%']
green_yellow = [60, 50, 40]
red_pct = [40, 50, 60]

x = np.arange(len(sortie_rates))
width = 0.35

bars1 = ax.bar(x - width/2, green_yellow, width, label='Green/Yellow (Good)', color='#4a7c2e')
bars2 = ax.bar(x + width/2, red_pct, width, label='Red (Bad)', color='#cc3333')

ax.set_ylabel('Percentage')
ax.set_title('Figure 3.1 - Effects of Reductions in ROCAF Sortie Rates')
ax.set_xticks(x)
ax.set_xticklabels(sortie_rates)
ax.set_xlabel('ROC Sortie Rate')
ax.legend()
ax.set_ylim(0, 100)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{chart_dir}/fig3_1.png', dpi=150)
plt.close()

# ==================== Figure 3.2 - Effects of BVR Capabilities on Case Outcome ====================
fig, ax = plt.subplots(figsize=(6, 4))
cases = ['No BVR', 'AMRAAM\nonly', 'AA-12\nonly', 'Both']
green_yellow = [70, 80, 25, 65]
red_pct = [30, 20, 75, 35]

x = np.arange(len(cases))
width = 0.35

bars1 = ax.bar(x - width/2, green_yellow, width, label='Green/Yellow (Good)', color='#4a7c2e')
bars2 = ax.bar(x + width/2, red_pct, width, label='Red (Bad)', color='#cc3333')

ax.set_ylabel('Percentage')
ax.set_title('Figure 3.2 - Effects of BVR Capabilities on Case Outcome')
ax.set_xticks(x)
ax.set_xticklabels(cases)
ax.legend()
ax.set_ylim(0, 100)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{chart_dir}/fig3_2.png', dpi=150)
plt.close()

# ==================== Figure 3.3 - Effects of ROC Training on Case Outcome ====================
fig, ax = plt.subplots(figsize=(6, 4))
cases = ['80%\ntraining', '+24\nF-16', '+training\n(100%)']
green_pct = [50, 55, 65]
yellow_pct = [20, 20, 13]
red_pct = [30, 25, 22]

x = np.arange(len(cases))
width = 0.25

bars1 = ax.bar(x - width, green_pct, width, label='Green (Very Good)', color='#2d5016')
bars2 = ax.bar(x, yellow_pct, width, label='Yellow (Good)', color='#b8b800')
bars3 = ax.bar(x + width, red_pct, width, label='Red (Bad)', color='#cc3333')

ax.set_ylabel('Percentage')
ax.set_title('Figure 3.3 - Effects of ROC Training on Case Outcome')
ax.set_xticks(x)
ax.set_xticklabels(cases)
ax.legend()
ax.set_ylim(0, 100)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{chart_dir}/fig3_3.png', dpi=150)
plt.close()

# ==================== Figure 3.4 - Overall Effect of U.S. Involvement ====================
fig, ax = plt.subplots(figsize=(7, 4))
cases = ['No U.S.', 'CVW', 'FW', 'CVW+FW', '2CVW', '2CVW+FW']
good = [50, 65, 65, 80, 80, 92]
bad = [50, 35, 35, 20, 20, 8]

x = np.arange(len(cases))
width = 0.35

bars1 = ax.bar(x - width/2, good, width, label='Good Outcome', color='#4a7c2e')
bars2 = ax.bar(x + width/2, bad, width, label='Bad Outcome', color='#cc3333')

ax.set_ylabel('Percentage')
ax.set_title('Figure 3.4 - Overall Effect of U.S. Involvement')
ax.set_xticks(x)
ax.set_xticklabels(cases, fontsize=8)
ax.legend()
ax.set_ylim(0, 100)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{chart_dir}/fig3_4.png', dpi=150)
plt.close()

# ==================== Figure 3.5 - Effect of U.S. Involvement on Air Outcomes, Advanced Threat ====================
fig, ax = plt.subplots(figsize=(7, 4))
cases = ['No U.S.', '1 CVW', '1 FW', 'CVW+FW', '2 CVW', '2 CVW+FW']
good = [30, 50, 50, 55, 55, 78]
bad = [70, 50, 50, 45, 45, 22]

x = np.arange(len(cases))
width = 0.35

bars1 = ax.bar(x - width/2, good, width, label='Good Outcome', color='#4a7c2e')
bars2 = ax.bar(x + width/2, bad, width, label='Bad Outcome', color='#cc3333')

ax.set_ylabel('Percentage')
ax.set_title('Figure 3.5 - U.S. Involvement on Air Outcomes (Advanced Threat)')
ax.set_xticks(x)
ax.set_xticklabels(cases, fontsize=8)
ax.legend()
ax.set_ylim(0, 100)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{chart_dir}/fig3_5.png', dpi=150)
plt.close()

# ==================== Figure B.1 - Fraction of Package with First Shot ====================
fig, ax = plt.subplots(figsize=(6, 4))
vuln_diff = np.linspace(0, 0.9, 50)
first_shot = 0.5 + 0.5 * vuln_diff ** 0.2

ax.plot(vuln_diff, first_shot, 'b-', linewidth=2)
ax.fill_between(vuln_diff, first_shot, alpha=0.2)
ax.set_xlabel('Vulnerability Difference')
ax.set_ylabel('Fraction First Shot')
ax.set_title('Figure B.1 - Fraction of Package with First Shot')
ax.set_xlim(0, 0.9)
ax.set_ylim(0.4, 1.0)
ax.grid(True, alpha=0.3)
ax.axhline(y=0.5, color='r', linestyle='--', alpha=0.5, label='50% baseline')
ax.legend()

plt.tight_layout()
plt.savefig(f'{chart_dir}/figb_1.png', dpi=150)
plt.close()

# ==================== Figure B.2 - D-Day Sorties ====================
fig, ax = plt.subplots(figsize=(7, 4))
periods = ['Period 1', 'Period 2', 'Period 3', 'Period 4', 'Period 5', 'Period 6']

prc_sweep = [0, 0, 40, 20, 40, 0]
prc_oca = [0, 0, 50, 0, 50, 0]
prc_escort = [0, 0, 90, 0, 90, 0]
prc_dca = [0, 0, 0, 0, 0, 0]

roc_dca = [0, 0, 400, 200, 250, 0]

us_f15 = [5, 5, 20, 20, 20, 5]
us_fa18 = [5, 5, 27, 20, 28, 5]

x = np.arange(len(periods))
width = 0.15

ax.bar(x - 2*width, prc_sweep, width, label='PRC Sweep', color='#ff6666')
ax.bar(x - width, prc_escort, width, label='PRC Escort', color='#cc0000')
ax.bar(x, prc_oca, width, label='PRC OCA/AI', color='#990000')
ax.bar(x + width, roc_dca, width, label='ROC DCA', color='#3366cc')
ax.bar(x + 2*width, us_f15, width, label='US F-15', color='#66cc66')

ax.set_ylabel('Sorties')
ax.set_title('Figure B.2 - D-Day Sorties (Base Case)')
ax.set_xticks(x)
ax.set_xticklabels(periods, fontsize=8)
ax.legend(fontsize=7, loc='upper left')
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{chart_dir}/figb_2.png', dpi=150)
plt.close()

# ==================== Figure B.3 - D-Day Sortie Losses ====================
fig, ax = plt.subplots(figsize=(7, 4))
periods = ['Period 1-2', 'Period 3', 'Period 4-5']

prc_aa = [20, 120, 100]
prc_ga = [5, 15, 10]
roc_aa = [10, 80, 60]
roc_ga = [0, 20, 15]

x = np.arange(len(periods))
width = 0.2

ax.bar(x - 1.5*width, prc_aa, width, label='PRC A-A', color='#ff9999')
ax.bar(x - 0.5*width, prc_ga, width, label='PRC G-A', color='#ff3333')
ax.bar(x + 0.5*width, roc_aa, width, label='ROC A-A', color='#6699cc')
ax.bar(x + 1.5*width, roc_ga, width, label='ROC G-A', color='#336699')

ax.set_ylabel('Sortie Losses')
ax.set_title('Figure B.3 - D-Day Sortie Losses')
ax.set_xticks(x)
ax.set_xticklabels(periods)
ax.legend(fontsize=8)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{chart_dir}/figb_3.png', dpi=150)
plt.close()

# ==================== Figure B.4 - D-Day Aircraft Losses and Sorties ====================
fig, ax = plt.subplots(figsize=(8, 4))
aircraft = ['Q-5', 'JH-7', 'J-7', 'J-8', 'H-6', 'IDF', 'F-16A', 'Mirage', 'J-10', 'Su-27']
sorties = [100, 80, 200, 150, 50, 200, 180, 60, 50, 80]
losses = [15, 12, 58, 40, 4, 56, 27, 5, 10, 10]
loss_pct = [15, 15, 29, 27, 8, 28, 15, 8, 20, 13]

x = np.arange(len(aircraft))
width = 0.35

bars1 = ax.bar(x - width/2, sorties, width, label='Sorties', color='#4a7c2e', alpha=0.7)
bars2 = ax.bar(x + width/2, losses, width, label='Losses', color='#cc3333', alpha=0.7)

# Add percentage labels
for i, pct in enumerate(loss_pct):
    ax.text(x[i] + width/2, losses[i] + 2, f'{pct}%', ha='center', fontsize=7)

ax.set_ylabel('Count')
ax.set_title('Figure B.4 - D-Day Aircraft Losses and Sorties')
ax.set_xticks(x)
ax.set_xticklabels(aircraft, fontsize=7, rotation=45)
ax.legend()
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{chart_dir}/figb_4.png', dpi=150)
plt.close()

print(f'All {len(os.listdir(chart_dir))} charts generated in {chart_dir}/ directory.')
for f in sorted(os.listdir(chart_dir)):
    print(f'  - {f}')
