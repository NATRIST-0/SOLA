"""
SOLA - Séparation des données du mois de septembre dans un nouveau fichier CSV.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\GAYRARD\Desktop\MASTER\cours\final\sola\data\Somlit_Extraction_hydro_20250910_130041_49e25aa808a84afd.csv"
data = pd.read_csv(file_path, sep=';')

# Conversion de la colonne DATE en format datetime
data['DATE'] = pd.to_datetime(data['DATE (dd-mm-yyyy)'], format='%d/%m/%Y', errors='coerce')

# Filtrage des lignes où le mois est septembre (mois == 9)
septembre_data = data[data['DATE'].dt.month == 9]

# Création d’un nouveau fichier CSV avec uniquement les données de septembre
output_path = r"C:\Users\GAYRARD\Desktop\MASTER\Python\Somlit_Septembre_Eng.csv"
septembre_data.to_csv(output_path, sep=';', index=False)

print(f"Fichier créé : {output_path}")