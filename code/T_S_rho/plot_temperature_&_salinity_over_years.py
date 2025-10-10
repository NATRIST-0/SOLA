"""
SOLA - Plot temporel de la température & salinité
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
    for spine in [ax.spines['top'], ax.spines['top']]:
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
    ax.plot(xlim[1], ylim[1], marker=(3, 0, 0), color='k',
            transform=ax.transData, clip_on=False, markersize=8)
    
    # Récupérer les légendes
    handles1, labels1 = ax1.get_legend_handles_labels()
    handles2, labels2 = ax2.get_legend_handles_labels()
    handles = handles1 + handles2
    labels = labels1 + labels2
    desired_order = [0, 1]  # ici tu peux modifier l’ordre selon tes courbes

    ax.legend(
        [handles[i] for i in desired_order],
        [labels[i] for i in desired_order],
        loc='upper center',
        bbox_to_anchor=(0.5, 1.15),
        ncol=4,
        frameon=False
    )

    # Taille plot
    #fig.subplots_adjust(top=0.89,bottom=0.09,left=0.1,right=0.9)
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

plt.figure(figsize=(10, 10))
annees = sorted(data['ANNEE'].unique())
means = [np.mean(g) for g in grouped]
stds = [np.std(g) for g in grouped]

ax1=plt.gca()
ax1.plot(annees, means, color='#AF3E3E', label=r"$\overline{T} \pm T'$")
ax1.plot(annees, np.array(means) + np.array(stds), color='#AF3E3E', alpha=0.3)
ax1.plot(annees, np.array(means) - np.array(stds), color='#AF3E3E', alpha=0.3)
ax1.fill_between(annees, np.array(means) - np.array(stds), np.array(means) + np.array(stds), color='#CD5656', alpha=0.2)
ax1.set_ylabel('Température (°C)')
ax1.set_ylim(15, 30)

# Calcul des moyennes et écarts-types pour la salinité
grouped_sal = [group['SALINITE PSU'].dropna().values for _, group in data.groupby('ANNEE')]
means_sal = [np.mean(g) for g in grouped_sal]
stds_sal = [np.std(g) for g in grouped_sal]

# Axe y secondaire
ax2 = ax1.twinx()
ax2.plot(annees, means_sal, color='#1f77b4', label=r"$\overline{S} \pm S'$")
ax2.plot(annees, np.array(means_sal) + np.array(stds_sal), color='#1f77b4', alpha=0.3)
ax2.plot(annees, np.array(means_sal) - np.array(stds_sal), color='#1f77b4', alpha=0.3)
ax2.fill_between(annees, np.array(means_sal) - np.array(stds_sal), np.array(means_sal) + np.array(stds_sal), color='#1f77b4', alpha=0.15)
ax2.set_ylabel('Salinité (PSU)')
ax2.set_yticks(np.arange(35, 40, 1))
ax2.set_ylim(35, 39)

ax1.set_xlabel('Année')
plt.grid(True, axis='y', linestyle='--', alpha=0.7)
plot_layout_oceano_pos()
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
#ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
plt.show()
