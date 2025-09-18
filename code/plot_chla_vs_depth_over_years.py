"""
Concentration de NO3 au cours des années en fonction de la profondeur

pNO3- = flag ? vérifier les nombres
"""

import matplotlib.pyplot as plt
import matplotlib.cm as cm
import pandas as pd
import numpy as np
from matplotlib.colors import Normalize
import matplotlib.tri as tri


plt.rcParams.update({
    'font.family': 'Courier New',  # monospace font
    'font.size': 20,
    'axes.titlesize': 20,
    'axes.labelsize': 20,
    'xtick.labelsize': 20,
    'ytick.labelsize': 20,
    'legend.fontsize': 20,
    'figure.titlesize': 20,
})

def plot_layout_oceano():
    fig = plt.gcf()
    ax = plt.gca()

    ax.invert_yaxis()
    ax.xaxis.set_ticks_position('top')
    ax.xaxis.set_label_position('top')
    ax.grid(alpha=0.3)

    for spine in [ax.spines['right'], ax.spines['bottom']]:
        spine.set_color("lightgrey")

    for spine in ax.spines.values():
        spine.set_zorder(1)

    xlim = ax.get_xlim()
    ylim = ax.get_ylim()
    ax.margins(x=0, y=0)
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)

    ax.plot(xlim[1], ylim[1], ">k",
            transform=ax.transData, clip_on=False, markersize=8)
    ax.plot(xlim[0], ylim[0], marker=(3, 0, 180), color='k',
            transform=ax.transData, clip_on=False, markersize=8)

    fig.subplots_adjust(top=0.855, bottom=0.035, left=0.1, right=1.0)
    ax.set_title(ax.get_title(), pad=15)

# --- Lecture des données ---
file_path = r"C:\Users\GAYRARD\Desktop\MASTER\cours\final\sola\data\Somlit_Septembre.csv"
data = pd.read_csv(file_path, sep=';', encoding='latin-1')

# Conversion de la colonne de dates
data['DATE'] = pd.to_datetime(data['DATE (dd-mm-yyyy)'], format='%d/%m/%Y', errors='coerce')
data['ANNEE'] = data['DATE'].dt.year

# Trier les années uniques (pour une colormap cohérente)
years = sorted(data['ANNEE'].dropna().unique())

# Colormap et normalisation
cmap = plt.get_cmap('viridis')
norm = Normalize(vmin=min(years), vmax=max(years))

# --- Tracé ---
plt.figure(figsize=(10, 10))

# Création de la triangulation
x = data['ANNEE']
y = data['PROFONDEUR m']
F = data['FLUORESCENCE']
# Conversion de la fluorescence en concentration de chlorophylle a (µg/l)
# Convertir d'abord les coefs a et b concentrations d'eau de mer (ici c'est en acétone)
# Puis utiliser les facteurs a et b (eau de mer) pour convertir la fluorescence en [chl a]
a = 1.87618124172746
b = 0.967679379444093
z = (((F - b) / a) * 0.006) / 0.6

triang = tri.Triangulation(x, y)

# Contour rempli (zones colorées entre les points)
contour = plt.tricontourf(triang, z, cmap=cmap, levels=100)

# Points par-dessus
plt.scatter(x, y, c=z, cmap=cmap, edgecolors='black', linewidths=0.5, s=40, alpha=0.3)
cbar = plt.colorbar(contour, label='Concentration de chlorophylle a (µg/l)')

plt.xlabel('Année')
plt.ylabel('Profondeur (m)')
plt.title('Concentration de chlorophylle a au cours des années en fonction de la profondeur')

plot_layout_oceano()

plt.show()
