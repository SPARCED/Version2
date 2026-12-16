#!/usr/bin/env python
# -*- coding: utf-8 -*-

# --------------------------------------------------------- |
# P53 DYNAMICS BENCHMARK                                    |
# Compares to Erdem et al. Supplementary Figure 6b          |
# --------------------------------------------------------- |
# Increasing DNA damage amount in single cells leads to     |
# higher number of activated p53 peaks.                     |
# --------------------------------------------------------- |

# Adapted from Jonah R. Huggins by Aurore K. Amrit

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# Global settings
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 14,            # default size for all text
    'axes.titlesize': 16,       # axes title size
    'axes.labelsize': 14,       # x/y label size
    'xtick.labelsize': 12,      # x tick label size
    'ytick.labelsize': 12,      # y tick label size
    'legend.fontsize': 12       # legend font size
})

# Set up figure size
fig, axes = plt.subplots(4,1, figsize=(8,6))

NB_CELLS = 20
NB_CONCENTRATIONS = 4
concentrations = ['1 nM', '4 nM', '10 nM', '25 nM']

for concentration in range(1, NB_CONCENTRATIONS + 1):
    for cell in range(1, NB_CELLS + 1):

        ax = axes[concentration-1]

        data = pd.read_csv(f"p53 signaling_step_{concentration}_cell_{cell}.tsv", sep="\t", index_col=1)
        ax.plot(data.index / 3600, data['nuc_prot_a__P53_'], linewidth=4)
        ax.text(1.1, 0.5, concentrations[concentration-1], horizontalalignment='center',
                verticalalignment='center', transform=ax.transAxes, fontsize=12, weight='bold')

        if concentration == 1:
            ax.set_ylim(0, 20)
        else:
            ax.set_ylim(0, 1500)
        ax.set_xlim(0, 30)
        ax.set_xticks([])
        if concentration == 4:
            ax.set_xticks(np.arange(0, 31, step=5))

plt.subplots_adjust(hspace=0.5)
# Set the x-axis label
axes[3].set_xlabel('Time (hrs)', weight='bold', fontsize=20)
# Set the y-axis label
fig.text(0.0, 0.55, 'Active p53 (nM)', va='center', rotation='vertical', weight='bold', fontsize=20)
fig.text(0.9, 1, 'DNA\nDamage', va='center', weight='bold')
# Save & show
plt.tight_layout()
plt.savefig(f'./p53-dynamics.png', dpi=300)
plt.show()

