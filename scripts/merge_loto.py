import pandas as pd
import glob
import os

def load_loto_old(file_path):
    # Format 1976-2008
    # Les colonnes semblent être séparées par des points-virgules
    df = pd.read_csv(file_path, sep=';', encoding='iso-8859-1')
    # Colonnes d'intérêt: boule_1, boule_2, boule_3, boule_4, boule_5, boule_6
    # Note: Dans l'ancien loto, il y avait 6 boules et pas de numéro chance au début, 
    # puis un numéro complémentaire.
    # On va essayer de standardiser sur les 5 premières boules.
    cols = ['boule_1', 'boule_2', 'boule_3', 'boule_4', 'boule_5']
    return df[cols]

def load_loto_modern(file_path):
    # Format après 2008 (nouveau loto)
    df = pd.read_csv(file_path, sep=';', encoding='iso-8859-1')
    cols = ['boule_1', 'boule_2', 'boule_3', 'boule_4', 'boule_5', 'numero_chance']
    return df[cols]

# Liste des fichiers et leurs types
files = {
    'loto.csv': 'old',
    'nouveau_loto.csv': 'modern',
    'loto2017.csv': 'modern',
    'loto_201902.csv': 'modern',
    'loto_201911.csv': 'modern'
}

all_draws = []

for filename, ftype in files.items():
    path = os.path.join('/home/ubuntu/loto_data', filename)
    print(f"Processing {filename}...")
    try:
        if ftype == 'old':
            df = load_loto_old(path)
        else:
            df = load_loto_modern(path)
        all_draws.append(df)
    except Exception as e:
        print(f"Error processing {filename}: {e}")

# Fusionner toutes les boules pour la fréquence globale
# Pour l'ancien loto, on n'a pas de 'numero_chance' de la même manière
# On va créer deux datasets : un pour les 5 boules principales (toute l'histoire)
# et un pour le numéro chance (depuis 2008)

main_balls = []
chance_balls = []

for df in all_draws:
    # 5 boules principales
    main_balls.append(df[['boule_1', 'boule_2', 'boule_3', 'boule_4', 'boule_5']])
    # Numéro chance si présent
    if 'numero_chance' in df.columns:
        chance_balls.append(df[['numero_chance']])

df_main = pd.concat(main_balls)
df_chance = pd.concat(chance_balls)

df_main.to_csv('/home/ubuntu/loto_data/all_main_balls.csv', index=False)
df_chance.to_csv('/home/ubuntu/loto_data/all_chance_balls.csv', index=False)

print(f"Total main draws: {len(df_main)}")
print(f"Total chance draws: {len(df_chance)}")
