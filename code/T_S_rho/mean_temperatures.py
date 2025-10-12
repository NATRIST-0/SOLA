"""
temperature_monthly_mean_std.py
"""

import pandas as pd
import matplotlib.pyplot as plt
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

def plot_layout():
    fig = plt.gcf()
    ax = plt.gca()
    # style des axes
    for spine in [ax.spines['right'], ax.spines['top']]:
        spine.set_color("lightgrey")
    for spine in ax.spines.values():
        spine.set_zorder(1)

    # garder les limites actuelles
    xlim = ax.get_xlim()
    ylim = ax.get_ylim()
    ax.margins(x=0, y=0)
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)

    # flèches aux extrémités des axes
    ax.plot(xlim[1], ylim[0], ">k", transform=ax.transData, clip_on=False, markersize=8)
    ax.plot(xlim[0], ylim[1], "^k", transform=ax.transData, clip_on=False, markersize=8)

    # Récupérer les légendes
    handles, labels = ax.get_legend_handles_labels()
    desired_order = [0, 1]  # ici tu peux modifier l’ordre selon tes courbes

    ax.legend(
        [handles[i] for i in desired_order],
        [labels[i] for i in desired_order],
        loc='upper center',
        bbox_to_anchor=(0.5, 1.12),
        ncol=4,
        frameon=False
    )

    # grille
    ax.grid(True, which='major', linestyle='-', linewidth=0.75, alpha=0.25)
    ax.minorticks_on()
    ax.grid(True, which='minor', linestyle='-', linewidth=0.25, alpha=0.15)
    ax.set_axisbelow(True)

    ax.set_title(ax.get_title(), pad=15)

# Lecture des données
file_path = r"C:\Users\GAYRARD\Documents\GitHub\SOLA\data\Somlit_Extraction_ctd_20250910_125709_7dfc90e8d9d6cc14.csv"
data = pd.read_csv(file_path, sep=';', encoding='latin-1')
print(data.columns.tolist())

# Conversion de la colonne de dates
data['DATE'] = pd.to_datetime(data['DATE (dd-mm-yyyy)'], format='%d/%m/%Y', errors='coerce')

# Extraire le mois
data['MOIS'] = data['DATE'].dt.month

# Moyenne et écart-type par mois (toutes années confondues)
monthly_stats = data[data['TEMPERATURE Â°C'] != 999999].groupby('MOIS')['TEMPERATURE Â°C'].agg(['mean', 'std'])

# Plot
plt.figure(figsize=(10, 10))

mois = np.arange(1, 13)
moyennes = monthly_stats['mean']
ecarts = monthly_stats['std']

plt.plot(mois, moyennes, '-o', color='steelblue', label='Moyenne mensuelle')
plt.fill_between(mois, moyennes - ecarts, moyennes + ecarts,
                 color='steelblue', alpha=0.3, label='± 1 écart-type')

plt.xlabel('Mois')
plt.xticks(mois, ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Juin',
                  'Juil', 'Août', 'Sep', 'Oct', 'Nov', 'Déc'])
plt.ylabel('Température (°C)')
plt.ylim(10, 26)
#plt.title('Moyennes mensuelles des températures (±1σ)')
plt.legend()
plot_layout()
plt.show()
