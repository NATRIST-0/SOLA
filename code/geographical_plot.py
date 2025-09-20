"""
geo plot to localize Banuyls-sur-Mer 
"""

import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature

plt.rcParams.update({
    'font.family': 'Courier New',
    'font.size': 20,
})

# Coordonnées des villes
banyuls = (3.129, 42.483)
toulouse = (1.444, 43.604)
espagne = (2.8, 42.34)

# Création de la figure
fig = plt.figure(figsize=(6, 10))
ax = plt.axes(projection=ccrs.PlateCarree())
ax.set_extent([1.0, 3.5, 42.3, 43.9])

# Traits géographiques
ax.add_feature(cfeature.COASTLINE, linewidth=0.7)
ax.add_feature(cfeature.BORDERS, linestyle=':')
ax.add_feature(cfeature.LAND, facecolor='lightgray')
ax.add_feature(cfeature.OCEAN, facecolor='lightblue')
ax.add_feature(cfeature.LAKES, facecolor='lightblue', alpha=0.5)
ax.add_feature(cfeature.RIVERS, linewidth=0.5)
ax.add_feature(cfeature.STATES, linestyle='--', edgecolor='gray')

# Points et noms
ax.plot(*banyuls, 'ro', markersize=8)
ax.plot(*toulouse, 'bo', markersize=8)
ax.plot(*espagne, 'yo', markersize=8)

ax.text(banyuls[0], banyuls[1]+0.04, "Banyuls-sur-Mer", fontsize=14, ha='center', va='bottom', fontweight='bold')
ax.text(toulouse[0], toulouse[1]+0.04, "Toulouse", fontsize=14, ha='center', va='bottom', fontweight='bold')
ax.text(espagne[0], espagne[1]+0.04, "Espagne", fontsize=14, ha='center', va='bottom', fontweight='bold')

# Texte Golfe du Lion
ax.text(3.1, 42.8, "Golfe\ndu Lion",
        fontsize=14, color='navy', fontstyle='italic', fontweight='bold',
        transform=ccrs.PlateCarree(), alpha=0.7)

# Grille
gl = ax.gridlines(draw_labels=True, linestyle='--', color='gray', alpha=0.3)
gl.top_labels = False
gl.right_labels = False

# -----------------------------
# AJOUT D'UNE BOUSSOLE (N)
# -----------------------------
# Position en coordonnées relatives à l'axe (axes fraction)
x, y = 0.9, 0.9  # proche du coin supérieur droit

# Trait vertical vers le Nord
ax.annotate('', xy=(x, y+0.05), xytext=(x, y),
            xycoords='axes fraction', textcoords='axes fraction',
            arrowprops=dict(facecolor='red', edgecolor='black', width=2, headwidth=10))

# Lettre "N"
ax.text(x, y+0.06, 'N', transform=ax.transAxes,
        ha='center', va='bottom', fontsize=14, fontweight='bold')
# -----------------------------

plt.show()
