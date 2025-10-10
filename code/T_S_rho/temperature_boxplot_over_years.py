"""
temperature_boxplot_over_years.py
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import numpy as np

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

def plot_layout_oceano_pos():
    fig = plt.gcf()
    ax = plt.gca()

    ax.grid(alpha=0.3)  # Grille légère
    # D'abord, dessiner les spines en dessous des flèches
    for spine in [ax.spines['right'], ax.spines['top']]:
        spine.set_color("lightgrey")
    # Mettre les spines en dessous des flèches
    for spine in ax.spines.values():
        spine.set_zorder(1)

    # Ajout des flèches
    xlim = ax.get_xlim()
    ylim = ax.get_ylim()
    # Forcer les marges
    ax.margins(x=0, y=0)
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)
    # Flèches au bout des axes
    ax.plot(xlim[1], ylim[0], ">k",
            transform=ax.transData, clip_on=False, markersize=8)
    ax.plot(xlim[0], ylim[1], marker=(3, 0, 0), color='k',
            transform=ax.transData, clip_on=False, markersize=8)

    # Taille plot
    fig.subplots_adjust(top=0.89,bottom=0.09,left=0.1,right=0.9)
    # Remonter le titre en ajustant son emplacement avec 'pad'
    ax.set_title(ax.get_title(), pad=15)

# Lecture des données
file_path = r"C:\Users\GAYRARD\Desktop\MASTER\cours\final\sola\data\Somlit_Septembre.csv"
data = pd.read_csv(file_path, sep=';', encoding='latin-1')

# Conversion de la colonne de dates
data['DATE'] = pd.to_datetime(data['DATE (dd-mm-yyyy)'], format='%d/%m/%Y', errors='coerce')

# Extraire l'année
data['ANNEE'] = data['DATE'].dt.year

# Regrouper les températures par année
grouped = [group['TEMPERATURE °C'].dropna().values for _, group in data.groupby('ANNEE')]

plt.figure(figsize=(10, 6))
box = plt.boxplot(grouped, positions=data['ANNEE'].unique(), widths=0.6, patch_artist=True)

colors = cm.Blues(np.linspace(0.4, 0.8, len(box['boxes'])))

for patch, color in zip(box['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_edgecolor('black')
for whisker, color in zip(box['whiskers'], np.repeat(colors, 2, axis=0)):  # 2 whiskers par boîte
    whisker.set_color(color)

plt.xlabel('Année')
years = np.sort(data['ANNEE'].unique())
plt.xticks(ticks=years[::2], labels=years[::2])
plt.ylabel('Température (°C)')
plt.ylim(10, 30)
plt.title('Distribution des températures en septembre par année')
plt.grid(True, axis='y', linestyle='--', alpha=0.7)
plot_layout_oceano_pos()
plt.show()
