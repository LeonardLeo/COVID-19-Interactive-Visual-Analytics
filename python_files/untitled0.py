# -*- coding: utf-8 -*-
"""
Created on Mon May  6 00:10:54 2024

@author: lEO
"""

from matplotlib import cm
import matplotlib

cmap = cm.get_cmap('RdBu', len(data_to_plot)) # set how many colors you want in color map
# modify colormap
alpha = 0.8
colors = []
for ind in range(cmap.N):
    c = []
    for x in cmap(ind)[:3]: c.append(x*alpha)
    colors.append(tuple(c))
my_cmap = matplotlib.colors.ListedColormap(colors, name = 'cmap_new')

plt.figure(figsize = (13, 15))
heatmap = sns.heatmap(data_to_plot.iloc[:, :-1], 
                      cmap = my_cmap, 
                      linewidths = 1, 
                      linecolor = "white",
                      cbar_kws = {"orientation": 'horizontal', 
                                  "pad": 0.1, 
                                  "aspect": 20,
                                  "shrink": 0.75,
                                  "location": "top",
                                  "ticks": [0, 10000, 20000, 30000],
                                  "drawedges": False})

# Move the xaxis ticks to the top
heatmap.xaxis.tick_top()
# Remove labels from x and y axis
heatmap.set_xlabel('')
heatmap.set_ylabel('')

# Specifying locations for xticks above
x_ticks = [0, 7, 14] # Using the number of distances for each tick in diagram
x_tick_labels = data_to_plot.columns[x_ticks]

heatmap.set_xticks(x_ticks)
heatmap.set_xticklabels(x_tick_labels, rotation=90)

# Add another y-axis to the right
heatmap_second_axis = heatmap.twinx()
heatmap_second_axis.set_ylabel('')
heatmap_second_axis.set_yticks(range(len(top_10_countries)))
heatmap_second_axis.set_yticklabels(data_to_plot.sort_values("Total")["Total"])

# Adding text to frame - "TOTAL"
plt.text(22.9, 9.6, 
         "Total", 
         rotation = 0, 
         va = "center", 
         ha = "center",
         fontweight = 830,
         fontsize = "xx-large")

# Adding text to frame - "New Daily confirmed cases"
plt.text(5.3, 11.3, 
         "New daily confirmed cases", 
         rotation = 0, 
         va = "center", 
         ha = "center",
         fontweight = 830,
         fontsize = "xx-large")

plt.tight_layout()
plt.show()
 
