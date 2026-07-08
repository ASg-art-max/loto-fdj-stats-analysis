import pandas as pd

# Charger les données
df_main = pd.read_csv('/home/ubuntu/loto_data/all_main_balls.csv')

# Analyse Pairs/Impairs
def count_even_odd(row):
    evens = sum(1 for x in row if x % 2 == 0)
    odds = 5 - evens
    return f"{evens}P-{odds}I"

df_main['pair_impair'] = df_main.apply(count_even_odd, axis=1)
pi_counts = df_main['pair_impair'].value_counts(normalize=True) * 100

# Analyse Hauts/Bas (1-24 vs 25-49)
def count_high_low(row):
    highs = sum(1 for x in row if x >= 25)
    lows = 5 - highs
    return f"{highs}H-{lows}B"

# On ne prend que les 5 premières colonnes pour l'analyse
df_main['haut_bas'] = df_main[['boule_1', 'boule_2', 'boule_3', 'boule_4', 'boule_5']].apply(count_high_low, axis=1)
hb_counts = df_main['haut_bas'].value_counts(normalize=True) * 100

with open('/home/ubuntu/loto_data/repartition_stats.txt', 'w') as f:
    f.write("=== ANALYSE DE LA REPARTITION DES COMBINAISONS ===\n\n")
    f.write("--- REPARTITION PAIRS (P) / IMPAIRS (I) ---\n")
    for pattern, perc in pi_counts.items():
        f.write(f"Configuration {pattern} : {perc:.2f}%\n")
    
    f.write("\n--- REPARTITION HAUTS (H >= 25) / BAS (B < 25) ---\n")
    for pattern, perc in hb_counts.items():
        f.write(f"Configuration {pattern} : {perc:.2f}%\n")
