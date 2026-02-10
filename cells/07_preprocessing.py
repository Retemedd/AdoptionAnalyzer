# MARKDOWN: ## 7. Preprocessing e Train/Test Split
# Ora prepariamo i dati per il modello:
# 1. **Puliamo i NaN** nelle feature
# 2. **Dividiamo** in Training (80%) e Test (20%)
# 3. **Standardizziamo** le feature numeriche (mettiamo tutto sulla stessa scala)
#
# La divisione Train/Test e fondamentale: il modello "studia" sul training set,
# e poi lo "interroghiamo" sul test set per vedere se ha davvero imparato.

# CODE CELLA 1: Preparazione X e y
X = df[feature_columns].copy()
y = df['adopted_within_90_days'].copy()

# Riempiamo eventuali NaN con la mediana
X = X.fillna(X.median())

print(f'X shape: {X.shape} (righe x feature)')
print(f'y shape: {y.shape}')
print(f'\nDistribuzione target:')
print(f'  0 (non adottato entro 90gg): {(y==0).sum():,}')
print(f'  1 (adottato entro 90gg):     {(y==1).sum():,}')

# CODE CELLA 2: Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y
)

print(f'Training set: {len(X_train):,} righe ({len(X_train)/len(X)*100:.0f}%)')
print(f'Test set:     {len(X_test):,} righe ({len(X_test)/len(X)*100:.0f}%)')
print(f'\nProporzione classe 1 nel training: {y_train.mean()*100:.1f}%')
print(f'Proporzione classe 1 nel test:     {y_test.mean()*100:.1f}%')
print('(Sono uguali grazie alla stratificazione!)')

# CODE CELLA 3: Standardizzazione
scaler = StandardScaler()
cols_to_scale = ['age_months']  # Solo la feature continua

X_train_scaled = X_train.copy()
X_test_scaled = X_test.copy()

X_train_scaled[cols_to_scale] = scaler.fit_transform(X_train[cols_to_scale])
X_test_scaled[cols_to_scale] = scaler.transform(X_test[cols_to_scale])

print('Standardizzazione completata!')
print(f"\nPrima dello scaling - age_months: media={X_train['age_months'].mean():.1f}, std={X_train['age_months'].std():.1f}")
print(f"Dopo lo scaling - age_months:  media={X_train_scaled['age_months'].mean():.4f}, std={X_train_scaled['age_months'].std():.4f}")
print('(Dopo lo scaling la media e ~0 e la deviazione standard ~1)')
