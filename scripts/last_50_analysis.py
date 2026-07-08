import pandas as pd

# Charger les données les plus récentes
df_recent = pd.read_csv('/home/ubuntu/loto_data/loto_201911.csv', sep=';', encoding='iso-8859-1')

# Analyser les 50 derniers tirages
df_50 = df_recent.head(50)

cols = ['boule_1', 'boule_2', 'boule_3', 'boule_4', 'boule_5']
main_50 = df_50[cols].values.flatten()
counts_50 = pd.Series(main_50).value_counts()

chance_50 = df_50['numero_chance'].value_counts()

# Filtrer les numéros "en forme" (sortis au moins 7 fois sur 50, soit > 14%)
hot_numbers = counts_50[counts_50 >= 7].index.tolist()

# Séparer par caractéristiques
pairs = [n for n in hot_numbers if n % 2 == 0]
odds = [n for n in hot_numbers if n % 2 != 0]
highs = [n for n in hot_numbers if n >= 25]
lows = [n for n in hot_numbers if n < 25]

with open('/home/ubuntu/loto_data/analysis_50.txt', 'w') as f:
    f.write("=== ANALYSE DES 50 DERNIERS TIRAGES ===\n\n")
    f.write("Numéros les plus fréquents (>14% d'apparition) :\n")
    for n in hot_numbers:
        f.write(f"Numéro {n} : {counts_50[n]} fois\n")
    
    f.write("\nNuméros Chance les plus fréquents :\n")
    for n in chance_50.head(3).index:
        f.write(f"Chance {n} : {chance_50[n]} fois\n")

    f.write("\n--- SELECTION OPTIMISEE (Structure 3P-2I / 3H-2B) ---\n")
    # On va construire une combinaison basée sur ces numéros "chauds"
    # Tout en respectant les structures 3P-2I et 3H-2B
    f.write("Paires disponibles : " + str(pairs) + "\n")
    f.write("Impairs disponibles : " + str(odds) + "\n")
    f.write("Hauts disponibles : " + str(highs) + "\n")
    f.write("Bas disponibles : " + str(lows) + "\n")
