# MARKDOWN: ## 6. Feature Engineering
# Ora trasformiamo le colonne "testuali" in **numeri** che il modello puo capire.
# Creiamo variabili binarie (0/1) per ogni caratteristica importante.
# Questo processo si chiama **feature engineering** ed e fondamentale per le performance del modello.

# CODE CELLA 1: Creazione feature
print('Creazione feature per il modello...\n')

# Tipo animale
df['is_dog'] = (df['animal_type'] == 'Dog').astype(int)

# Eta
df['is_puppy_kitten'] = (df['age_months'] < 6).astype(int)
df['is_young'] = ((df['age_months'] >= 6) & (df['age_months'] < 24)).astype(int)
df['is_senior'] = (df['age_months'] >= 120).astype(int)

# Sesso e sterilizzazione
df['is_neutered'] = df['sex_upon_intake'].str.contains('Neutered|Spayed', case=False, na=False).astype(int)
df['is_intact'] = df['sex_upon_intake'].str.contains('Intact', case=False, na=False).astype(int)
df['is_male'] = df['sex_upon_intake'].str.contains('Male', case=False, na=False).astype(int)

# Condizione di ingresso
df['is_normal'] = (df['intake_condition'] == 'Normal').astype(int)
df['is_sick'] = (df['intake_condition'] == 'Sick').astype(int)
df['is_injured'] = (df['intake_condition'] == 'Injured').astype(int)

# Tipo di ingresso
df['is_stray'] = (df['intake_type'] == 'Stray').astype(int)
df['is_owner_surrender'] = (df['intake_type'] == 'Owner Surrender').astype(int)
df['is_euthanasia_request'] = (df['intake_type'] == 'Euthanasia Request').astype(int)

# Razza
df['is_mix'] = df['breed'].str.contains('Mix', case=False, na=False).astype(int)
df['is_pitbull'] = df['breed'].str.contains('Pit Bull', case=False, na=False).astype(int)

# Colore
df['is_black'] = df['color'].str.startswith('Black', na=False).astype(int)
df['has_white'] = df['color'].str.contains('White', case=False, na=False).astype(int)

# Lista feature finali
feature_columns = [
    'age_months', 'is_dog', 'is_puppy_kitten', 'is_young', 'is_senior',
    'is_neutered', 'is_intact', 'is_male',
    'is_normal', 'is_sick', 'is_injured',
    'is_stray', 'is_owner_surrender', 'is_euthanasia_request',
    'is_mix', 'is_pitbull', 'is_black', 'has_white'
]

print(f'Feature create: {len(feature_columns)}')
for f in feature_columns:
    print(f'  - {f}')

# CODE CELLA 2: Matrice di correlazione con il target
corr_with_target = df[feature_columns + ['adopted_within_90_days']].corr()['adopted_within_90_days'].drop('adopted_within_90_days').sort_values()

fig, ax = plt.subplots(figsize=(10, 8))
colors_corr = ['#e74c3c' if c < 0 else '#27ae60' for c in corr_with_target]
ax.barh(corr_with_target.index, corr_with_target.values, color=colors_corr, edgecolor='black')
ax.axvline(x=0, color='black', linewidth=1)
ax.set_xlabel('Correlazione con il Target')
ax.set_title('Correlazione Feature vs Adozione entro 90gg\n(Verde = favorisce, Rosso = sfavorisce)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()
