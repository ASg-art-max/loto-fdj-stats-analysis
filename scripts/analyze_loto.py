import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Charger les données
df_main = pd.read_csv('/home/ubuntu/loto_data/all_main_balls.csv')
df_chance = pd.read_csv('/home/ubuntu/loto_data/all_chance_balls.csv')

# Analyse des boules principales
all_main_values = df_main.values.flatten()
main_counts = pd.Series(all_main_values).value_counts().sort_index()

# Analyse des numéros chance
chance_counts = df_chance['numero_chance'].value_counts().sort_index()

# Calcul des probabilités théoriques
# Loto moderne (depuis 2008): 5 numéros parmi 49 + 1 numéro chance parmi 10
# Loto ancien (avant 2008): 6 numéros parmi 49 (puis 5 parmi 49 + complémentaire)
# Note: Pour simplifier, on analyse la fréquence brute observée.

# Top 10 des numéros les plus fréquents
top_10_main = main_counts.sort_values(ascending=False).head(10)
# Top 5 des numéros chance les plus fréquents
top_5_chance = chance_counts.sort_values(ascending=False).head(5)

# Moins fréquents
bottom_10_main = main_counts.sort_values(ascending=True).head(10)

# Sauvegarde des résultats texte
with open('/home/ubuntu/loto_data/stats_summary.txt', 'w') as f:
    f.write("=== ANALYSE STATISTIQUE DU LOTO FDJ (1976-2026) ===\n\n")
    f.write(f"Nombre total de tirages analyses : {len(df_main)}\n")
    f.write(f"Nombre de tirages avec numero chance (depuis 2008) : {len(df_chance)}\n\n")
    
    f.write("--- TOP 10 NUMEROS LES PLUS SORTIS (BOULES PRINCIPALES) ---\n")
    for num, count in top_10_main.items():
        freq = (count / len(df_main)) * 100
        f.write(f"Numero {int(num)} : {count} fois ({freq:.2f}% des tirages)\n")
    
    f.write("\n--- TOP 5 NUMEROS CHANCE LES PLUS SORTIS ---\n")
    for num, count in top_5_chance.items():
        freq = (count / len(df_chance)) * 100
        f.write(f"Numero Chance {int(num)} : {count} fois ({freq:.2f}% des tirages)\n")

    f.write("\n--- 10 NUMEROS LES MOINS SORTIS (BOULES PRINCIPALES) ---\n")
    for num, count in bottom_10_main.items():
        freq = (count / len(df_main)) * 100
        f.write(f"Numero {int(num)} : {count} fois ({freq:.2f}% des tirages)\n")

# Visualisations
plt.figure(figsize=(15, 6))
sns.barplot(x=main_counts.index.astype(int), y=main_counts.values, palette='viridis')
plt.title('Fréquence d\'apparition des numéros du Loto (1976-2026)')
plt.xlabel('Numéro')
plt.ylabel('Nombre d\'apparitions')
plt.savefig('/home/ubuntu/loto_data/main_frequency.png')

plt.figure(figsize=(10, 5))
sns.barplot(x=chance_counts.index.astype(int), y=chance_counts.values, palette='magma')
plt.title('Fréquence d\'apparition des numéros Chance (Depuis 2008)')
plt.xlabel('Numéro Chance')
plt.ylabel('Nombre d\'apparitions')
plt.savefig('/home/ubuntu/loto_data/chance_frequency.png')

print("Analyse terminée. Fichiers générés dans /home/ubuntu/loto_data/")
