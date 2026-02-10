# MARKDOWN: ## 3. Pulizia dei Dati
# Prima di analizzare, dobbiamo pulire i dati:
# 1. **Filtrare solo cani e gatti** - gli altri animali (pipistrelli, procioni, opossum) non sono adottabili per legge
# 2. **Rimuovere righe con dati mancanti critici**

# CODE CELLA 1:
print('Tipi di animali nel dataset:')
print(df['animal_type'].value_counts())

# CODE CELLA 2:
# Filtriamo SOLO cani e gatti
df = df[df['animal_type'].isin(['Dog', 'Cat'])].copy()
print(f'Dopo il filtro (solo cani e gatti): {len(df):,} righe')
print(df['animal_type'].value_counts())

# CODE CELLA 3:
print('Tipi di outcome:')
print(df['outcome_type'].value_counts())

# CODE CELLA 4:
# Rimuoviamo righe con valori mancanti nelle colonne critiche
colonne_critiche = ['sex_upon_intake', 'intake_condition', 'intake_type', 
                    'age_upon_intake_(days)', 'outcome_type', 'time_in_shelter_days']
df = df.dropna(subset=colonne_critiche).copy()
print(f'Dopo rimozione mancanti: {len(df):,} righe')
