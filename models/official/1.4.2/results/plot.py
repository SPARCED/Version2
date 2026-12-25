#!/usr/bin/env python
# -*- coding: utf-8 -*-

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

NB_CELLS = 20

plot_loop = True
matplotlib.rcParams['font.sans-serif'] = ['arial']
font_param = {'family':'arial', 'size':15}
while plot_loop:
    compound = input("Enter compound: ")
    if compound != "STOP":
        fig = plt.figure(figsize=(8, 5), dpi=300, facecolor='w', edgecolor='k')
        for i in range(0, NB_CELLS):
            data = pd.read_csv(f"cell_cycle_v142_step_2_cell_{i+1}.tsv", sep="\t", index_col=1)
            plt.plot(data.index / 3600, data[compound], linewidth=3)
        plt.ylabel('Concentration (nM)', fontdict = font_param)
        plt.xlabel('Time (hours)', fontdict = font_param)
        plt.title(compound, fontdict = font_param)
        #plt.xticks(np.arange(0, (/3600)+1, step=0.5), fontsize=15)           # Adjust x-ticks here
        plt.yticks(fontsize=15)
        plt.savefig(f"plots/{compound}.png", format='png', bbox_inches='tight')
        plt.show()
    else:
        plot_loop = False
