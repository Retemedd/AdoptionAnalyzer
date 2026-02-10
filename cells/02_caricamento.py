# MARKDOWN: ## 2. Caricamento ed Esplorazione dei Dati
# Carichiamo il CSV e diamo una prima occhiata: quante righe, quante colonne, che tipo di dati contiene.

# CODE CELLA 1:
df = pd.read_csv('aac_intakes_outcomes.csv')
print(f'Dataset caricato: {df.shape[0]:,} righe x {df.shape[1]} colonne')
print(f'\nPrime 3 righe:')
df.head(3)

# CODE CELLA 2:
print('Colonne e tipi di dato:')
print('=' * 50)
for col in df.columns:
    n_null = df[col].isna().sum()
    null_str = f' ({n_null} mancanti)' if n_null > 0 else ''
    print(f'  {col:<35} {str(df[col].dtype):<10}{null_str}')

# CODE CELLA 3:
df.describe().round(2)

# MARKDOWN:
# **Cosa notiamo:**
# - Il dataset ha 41 colonne - molte sono ridondanti (es. eta in giorni E in anni)
# - `time_in_shelter_days` ci dice quanto tempo ogni animale e rimasto nel rifugio - perfetto per il nostro target!
# - `outcome_type` ci dice come e finita la storia (Adoption, Transfer, Euthanasia, ecc.)
# - Ci sono info su razza, colore, eta, sesso, condizione di ingresso
