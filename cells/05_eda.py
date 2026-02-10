# MARKDOWN: ## 5. Analisi Esplorativa (EDA)
# Guardiamo i dati per capire quali fattori influenzano l'adozione entro 90 giorni.
# ### 5.1 Tempo in rifugio

# CODE CELLA 1: Distribuzione tempo in rifugio
tasso_medio = df['adopted_within_90_days'].mean() * 100

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
axes[0].hist(df['time_in_shelter_days'].clip(upper=200), bins=80, color='#3498db', edgecolor='black', alpha=0.7)
axes[0].axvline(x=90, color='red', linestyle='--', linewidth=2, label='Soglia 90 giorni')
axes[0].axvline(x=df['time_in_shelter_days'].median(), color='orange', linestyle='--', linewidth=2, 
                label=f"Mediana: {df['time_in_shelter_days'].median():.1f}gg")
axes[0].set_xlabel('Giorni in rifugio')
axes[0].set_ylabel('Numero animali')
axes[0].set_title('Distribuzione Tempo in Rifugio', fontsize=14, fontweight='bold')
axes[0].legend()

df.boxplot(column='time_in_shelter_days', by='animal_type', ax=axes[1])
axes[1].set_ylim(0, 100)
axes[1].set_title('Tempo in Rifugio per Tipo', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Tipo Animale')
axes[1].set_ylabel('Giorni')
plt.suptitle('')
plt.tight_layout()
plt.show()

# MARKDOWN: ### 5.2 Tasso di adozione per Tipo Animale e Eta

# CODE CELLA 2: Cani vs Gatti
adoption_by_type = df.groupby('animal_type')['adopted_within_90_days'].agg(['mean', 'count'])
adoption_by_type.columns = ['tasso', 'n']
adoption_by_type['tasso'] = adoption_by_type['tasso'] * 100

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(adoption_by_type.index, adoption_by_type['tasso'], color=['#e67e22', '#3498db'], edgecolor='black', width=0.5)
ax.axhline(y=tasso_medio, color='red', linestyle='--', linewidth=2, label=f'Media: {tasso_medio:.1f}%')
for bar, (idx, row) in zip(bars, adoption_by_type.iterrows()):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
            f"{row['tasso']:.1f}%\n(n={int(row['n']):,})", ha='center', fontsize=11, fontweight='bold')
ax.set_ylabel('Tasso Adozione entro 90gg (%)')
ax.set_title('Cani vs Gatti: chi viene adottato di piu?', fontsize=14, fontweight='bold')
ax.legend()
ax.set_ylim(0, max(adoption_by_type['tasso']) + 15)
plt.tight_layout()
plt.show()

# CODE CELLA 3: Fasce di eta
df['age_months'] = df['age_upon_intake_(days)'] / 30.44

def categorize_age(months):
    if months < 6: return '1. Cucciolo (0-6m)'
    elif months < 24: return '2. Giovane (6m-2a)'
    elif months < 84: return '3. Adulto (2-7a)'
    elif months < 120: return '4. Maturo (7-10a)'
    else: return '5. Senior (>10a)'

df['age_category'] = df['age_months'].apply(categorize_age)

adoption_by_age = df.groupby('age_category')['adopted_within_90_days'].agg(['mean', 'count'])
adoption_by_age.columns = ['tasso', 'n']
adoption_by_age['tasso'] = adoption_by_age['tasso'] * 100

fig, ax = plt.subplots(figsize=(12, 6))
colors_age = ['#27ae60' if t > tasso_medio + 3 else '#e74c3c' if t < tasso_medio - 3 else '#95a5a6' for t in adoption_by_age['tasso']]
bars = ax.bar(range(len(adoption_by_age)), adoption_by_age['tasso'], color=colors_age, edgecolor='black')
ax.axhline(y=tasso_medio, color='blue', linestyle='--', linewidth=2, label=f'Media: {tasso_medio:.1f}%')
ax.set_xticks(range(len(adoption_by_age)))
ax.set_xticklabels(adoption_by_age.index, rotation=20, ha='right')
ax.set_ylabel('Tasso Adozione entro 90gg (%)')
ax.set_title('Tasso di Adozione per Fascia di Eta', fontsize=14, fontweight='bold')
ax.legend()
for bar, (idx, row) in zip(bars, adoption_by_age.iterrows()):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
            f"{row['tasso']:.1f}%\n(n={int(row['n']):,})", ha='center', fontsize=9, fontweight='bold')
plt.tight_layout()
plt.show()

# MARKDOWN: ### 5.3 Sesso/Sterilizzazione e Condizione di Ingresso

# CODE CELLA 4: Sesso e Condizione
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Sesso
adoption_by_sex = df.groupby('sex_upon_intake')['adopted_within_90_days'].agg(['mean','count'])
adoption_by_sex.columns = ['tasso','n']
adoption_by_sex['tasso'] = adoption_by_sex['tasso'] * 100
adoption_by_sex = adoption_by_sex.sort_values('tasso')
colors_s = ['#27ae60' if t > tasso_medio+3 else '#e74c3c' if t < tasso_medio-3 else '#95a5a6' for t in adoption_by_sex['tasso']]
axes[0].barh(adoption_by_sex.index, adoption_by_sex['tasso'], color=colors_s, edgecolor='black')
axes[0].axvline(x=tasso_medio, color='blue', linestyle='--', linewidth=2, label=f'Media: {tasso_medio:.1f}%')
axes[0].set_xlabel('Tasso Adozione (%)')
axes[0].set_title('Per Sesso/Sterilizzazione', fontsize=14, fontweight='bold')
axes[0].legend()

# Condizione
adoption_by_cond = df.groupby('intake_condition')['adopted_within_90_days'].agg(['mean','count'])
adoption_by_cond.columns = ['tasso','n']
adoption_by_cond['tasso'] = adoption_by_cond['tasso'] * 100
adoption_by_cond = adoption_by_cond.sort_values('tasso')
colors_c = ['#27ae60' if t > tasso_medio+3 else '#e74c3c' if t < tasso_medio-3 else '#95a5a6' for t in adoption_by_cond['tasso']]
axes[1].barh(adoption_by_cond.index, adoption_by_cond['tasso'], color=colors_c, edgecolor='black')
axes[1].axvline(x=tasso_medio, color='blue', linestyle='--', linewidth=2, label=f'Media: {tasso_medio:.1f}%')
axes[1].set_xlabel('Tasso Adozione (%)')
axes[1].set_title('Per Condizione di Ingresso', fontsize=14, fontweight='bold')
axes[1].legend()

plt.tight_layout()
plt.show()

# MARKDOWN:
# **Cosa abbiamo scoperto:**
# - I **cuccioli/gattini** hanno il tasso di adozione piu alto
# - Gli animali **sterilizzati** (Neutered/Spayed) vengono adottati di piu
# - Gli animali in condizione **Normal** hanno le migliori chance
# - Animali **malati, feriti o anziani** hanno tassi molto piu bassi
