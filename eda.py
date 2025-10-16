import pandas as pd

# Lecture du fichier CSV
df = pd.read_csv('data.csv')

# Affichage des 5 premières lignes
print(df.head())

print("Exploration des données terminée.")
