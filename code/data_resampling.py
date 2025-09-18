"""
Resampling years 2014 to 2017 of Somlit_Septembre.csv with a 2 min frequency

Les données n'ont pas la même fréquence d'échantillonnage pour chaque année.
Je garde 1 point par profondeur par mois pour chaque année.
Donc : moyenne de chaque analyte pour chaque profondeur pour chaque mois de septembre.
"""

import pandas as pd

# --- Chargement ---
file_path = r"C:\Users\GAYRARD\Desktop\MASTER\cours\final\sola\data\Somlit_Septembre.csv"
data = pd.read_csv(file_path, sep=';', encoding='latin-1')

# --- Créer un datetime complet ---
data['DATETIME'] = pd.to_datetime(
    data['DATE (dd-mm-yyyy)'] + ' ' + data['HEURE (hh:mm:ss)'],
    format='%d/%m/%Y %H:%M:%S',
    errors='coerce'
)
data['ANNEE'] = data['DATETIME'].dt.year
data['MOIS'] = data['DATETIME'].dt.month

# --- Filtrer uniquement septembre ---
data = data[data['MOIS'] == 9]

# --- Moyenne par (ANNEE, PROFONDEUR m) ---
# On calcule la moyenne uniquement pour les colonnes numériques
numeric_cols = data.select_dtypes(include='number').columns

# Colonnes non numériques à conserver (par ex nomSite, coordonnées) -> on prend le premier
non_numeric_cols = data.columns.difference(numeric_cols)

grouped = (
    data
    .groupby(['ANNEE', 'PROFONDEUR m'], as_index=False)
    .agg({**{col: 'mean' for col in numeric_cols},
          **{col: 'first' for col in non_numeric_cols}})
)

# --- Filtrage spécifique des profondeurs ---
# Séparer les périodes
df_2014_2017 = grouped[grouped['ANNEE'].between(2014, 2017)].copy()
df_2018_2025 = grouped[grouped['ANNEE'].between(2018, 2025)].copy()

# Garder uniquement les profondeurs entières pour 2014-2017
df_2014_2017 = df_2014_2017[df_2014_2017['PROFONDEUR m'] % 1 == 0]

# Supprimer les NaN
df_2014_2017 = df_2014_2017.dropna()
df_2018_2025 = df_2018_2025.dropna()

# Fusionner les deux jeux
final_df = pd.concat([df_2014_2017, df_2018_2025], ignore_index=True)

# --- Sauvegarde ---
output_path = r"C:\Users\GAYRARD\Desktop\MASTER\Python\Somlit_Septembre_merged.csv"
final_df.to_csv(output_path, sep=';', index=False, encoding='latin-1')

print("Fichier fusionné sauvegardé :", output_path)
