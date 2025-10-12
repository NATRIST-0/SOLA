import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

plt.rcParams.update({
    'font.family': 'Courier New',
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
    ax.set_box_aspect(1)
    ax.xaxis.set_ticks_position('top')
    ax.xaxis.set_label_position('top')
    ax.grid(alpha=0.3)

    for spine in [ax.spines['right'], ax.spines['bottom']]:
        spine.set_color("lightgrey")

    for spine in ax.spines.values():
        spine.set_zorder(1)
    plt.gca().invert_yaxis()
    xlim = ax.get_xlim()
    ylim = ax.get_ylim()
    ax.margins(x=0, y=0)
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)

    ax.plot(xlim[1], ylim[1], ">k", transform=ax.transData, clip_on=False, markersize=8)
    ax.plot(xlim[0], ylim[0], marker=(3, 0, 180), color='k',
            transform=ax.transData, clip_on=False, markersize=8)

    fig.subplots_adjust(top=0.855, bottom=0.035, left=0.1, right=1.0)
    ax.set_title(ax.get_title(), pad=15)

# --- Lecture du fichier ---
file_path = r"C:\Users\GAYRARD\Documents\GitHub\SOLA\data\Somlit_Extraction_ctd_2024.csv"
data = pd.read_csv(file_path, sep=';', encoding='latin-1')
print(data.columns.tolist())

# Conversion des types
data['DATE'] = pd.to_datetime(data['DATE'], format='%d/%m/%Y', errors='coerce')
data['MOIS'] = data['DATE'].dt.month

# --- Moyenne par profondeur et par mois ---
grouped = data.groupby(['MOIS', 'PROFONDEUR'])['TEMPERATURE'].mean().reset_index()

# --- Calcul des moyennes verticales mensuelles ---
monthly_mean_temp = grouped.groupby('MOIS')['TEMPERATURE'].mean()

# Identification des mois min et max
mois_min = monthly_mean_temp.idxmin()
mois_max = monthly_mean_temp.idxmax()

# --- Tracé ---
plt.figure(figsize=(10, 8))

months = ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Juin',
          'Juil', 'Août', 'Sep', 'Oct', 'Nov', 'Déc']

previous_mean = None
for mois, group in grouped.groupby('MOIS'):
    group = group.sort_values(by='PROFONDEUR')
    prof = group['PROFONDEUR'].values
    temp = group['TEMPERATURE'].values

    # Détermination de la couleur
    if mois == mois_min or mois == mois_max:
        color = 'red'
    elif previous_mean is not None:
        if monthly_mean_temp[mois] > previous_mean:
            color = 'green'   # réchauffement
        elif monthly_mean_temp[mois] < previous_mean:
            color = 'blue'    # refroidissement
        else:
            color = 'green'
    else:
        color = 'blue'  # premier mois (pas de comparaison possible)

    plt.plot(temp, prof, '-', color=color, linewidth=3)
    
    # Ajout du label du mois au début de la ligne (profondeur minimale)
    # Décalage vertical pour éloigner le texte de la courbe
    offset_y = -1  # décalage en mètres (négatif car axe y inversé)
    
    # Décalage horizontal spécifique pour certains mois
    offset_x = 0
    if months[mois-1] == 'Fév':
        offset_x = -0.2  # décalage vers la gauche
    elif months[mois-1] == 'Jan':
        offset_x = 0.2   # décalage vers la droite
    
    plt.text(temp[0] + offset_x, prof[0] + offset_y, months[mois-1], 
             fontsize=14, 
             color=color,
             ha='center', 
             va='bottom',
             rotation=90)
    
    previous_mean = monthly_mean_temp[mois]

plt.ylim(-3, 30)

plt.xlabel('Température (°C)')
plt.ylabel('Profondeur (m)')

# Création de la légende personnalisée avec labels assignés
line_extrema = Line2D([0], [0], color='red', lw=2, label='Extrêma')
line_crois = Line2D([0], [0], color='green', lw=2, label='Températures\ncroissantes')
line_decrois = Line2D([0], [0], color='blue', lw=2, label='Températures\ndécroissantes')

# Ajout des lignes à l'axe pour qu'elles apparaissent dans la légende
ax = plt.gca()
ax.add_artist(line_extrema)
ax.add_artist(line_crois)
ax.add_artist(line_decrois)

# Création de la légende
plt.legend(handles=[line_extrema, line_crois, line_decrois], 
          loc='lower center',
          bbox_to_anchor=(0, 0),
          ncol=3,
          frameon=False)

plot_layout_oceano()
plt.show()