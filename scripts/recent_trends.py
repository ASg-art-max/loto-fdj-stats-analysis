import pandas as pd

# Charger les données récentes
df_recent = pd.read_csv('/home/ubuntu/loto_data/loto_201911.csv', sep=';', encoding='iso-8859-1')

# On prend les 100 derniers tirages pour voir les tendances actuelles
df_last_100 = df_recent.head(100)

cols = ['boule_1', 'boule_2', 'boule_3', 'boule_4', 'boule_5']
recent_main = df_last_100[cols].values.flatten()
recent_main_counts = pd.Series(recent_main).value_counts().sort_values(ascending=False)

recent_chance = df_last_100['numero_chance'].value_counts().sort_values(ascending=False)

with open('/home/ubuntu/loto_data/recent_stats.txt', 'w') as f:
    f.write("=== TENDANCES SUR LES 100 DERNIERS TIRAGES ===\n\n")
    f.write("--- TOP 5 NUMEROS RECENTS ---\n")
    for num, count in recent_main_counts.head(5).items():
        f.write(f"Numero {int(num)} : {count} fois\n")
    
    f.write("\n--- TOP 3 NUMEROS CHANCE RECENTS ---\n")
    for num, count in recent_chance.head(3).items():
        f.write(f"Numero Chance {int(num)} : {count} fois\n")
