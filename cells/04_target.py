# MARKDOWN: ## 4. Definizione del Target
# Il nostro **target** (variabile obiettivo) e:
# > **adopted_within_90_days** = 1 se l'animale e stato adottato E il tempo in rifugio e <= 90 giorni, 0 altrimenti
#
# Un animale ha label **1** solo se e stato effettivamente adottato entro 3 mesi.
# Tutti gli altri (non adottati, adottati dopo 3 mesi, soppressi, trasferiti, ecc.) hanno label **0**.

# CODE CELLA 1:
df['adopted_within_90_days'] = (
    (df['outcome_type'] == 'Adoption') & 
    (df['time_in_shelter_days'] <= 90)
).astype(int)

n_pos = df['adopted_within_90_days'].sum()
n_neg = len(df) - n_pos
pct_pos = n_pos / len(df) * 100

print(f'Distribuzione del target:')
print(f'  NON adottato entro 90gg (0): {n_neg:,} ({100-pct_pos:.1f}%)')
print(f'  Adottato entro 90gg (1):     {n_pos:,} ({pct_pos:.1f}%)')

# CODE CELLA 2:
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
labels = ['Non adottato\nentro 90gg', 'Adottato\nentro 90gg']
counts = [n_neg, n_pos]
colors = ['#e74c3c', '#27ae60']

bars = axes[0].bar(labels, counts, color=colors, edgecolor='black')
axes[0].set_title('Distribuzione del Target', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Numero animali')
for bar, count in zip(bars, counts):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 500,
                 f'{count:,}', ha='center', fontsize=12, fontweight='bold')

axes[1].pie(counts, labels=labels, autopct='%1.1f%%', colors=colors, 
            explode=(0.02, 0.02), textprops={'fontsize': 12})
axes[1].set_title('Proporzione Classi', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()
