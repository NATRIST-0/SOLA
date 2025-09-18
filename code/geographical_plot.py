"""
geo plot to localize Banuyls-sur-Mer
"""

import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature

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

# Coordonnées des villes
banyuls = (3.129, 42.483)   # (lon, lat)
toulouse = (1.444, 43.604)
sola = (3.145, 42.4883)

# Création de la figure
fig = plt.figure(figsize=(6, 10))
ax = plt.axes(projection=ccrs.PlateCarree())

# Définir la zone affichée (zoom sur le sud-ouest de la France)
ax.set_extent([1.0, 3.5, 42.3, 43.9])  # [lon_min, lon_max, lat_min, lat_max]

# Ajouter les traits géographiques
ax.add_feature(cfeature.COASTLINE, linewidth=0.7)
ax.add_feature(cfeature.BORDERS, linestyle=':')
ax.add_feature(cfeature.LAND, facecolor='lightgray')
ax.add_feature(cfeature.OCEAN, facecolor='lightblue')
ax.add_feature(cfeature.LAKES, facecolor='lightblue', alpha=0.5)
ax.add_feature(cfeature.RIVERS, linewidth=0.5)
ax.add_feature(cfeature.STATES, linestyle='--', edgecolor='gray')

# Placer les points des deux villes
ax.plot(banyuls[0], banyuls[1], 'ro', markersize=8)
ax.plot(toulouse[0], toulouse[1], 'bo', markersize=8)
ax.plot(sola[0], sola[1], 'go', markersize=8)

# Ajouter les noms des villes
ax.text(banyuls[0], banyuls[1]+0.04, "Banyuls-sur-Mer", fontsize=14, ha='center', va='bottom', fontweight='bold')
ax.text(toulouse[0], toulouse[1]+0.04, "Toulouse", fontsize=14, ha='center', va='bottom', fontweight='bold')
ax.text(sola[0], sola[1]+0.04, "SOLA", fontsize=14, ha='center', va='bottom', fontweight='bold')

# Ajouter le texte "Golfe du Lion"
ax.text(3.1, 42.8, "Golfe\ndu Lion",
        fontsize=14, color='navy', fontstyle='italic', fontweight='bold',
        transform=ccrs.PlateCarree(), alpha=0.7)

# Ajouter une grille
ax.gridlines(draw_labels=False, linestyle='--', color='gray', alpha=0.5)
# Supprimer les ticks sur l'axe supérieur (top) et droit (right)
gl = ax.gridlines(draw_labels=True, linestyle='--', color='gray', alpha=0.5)
gl.top_labels = False
gl.right_labels = False

# Les ticks apparaissent sur l'axe supérieur et droit car draw_labels=True affiche par défaut les labels sur tous les côtés.
plt.show()
