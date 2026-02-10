# MARKDOWN: ## 8. Modellazione
# Proviamo 4 modelli diversi e vediamo quale predice meglio:
# 1. **Baseline (DummyClassifier)** - Il modello "stupido" che dice sempre la classe piu comune. Se gli altri non fanno meglio di questo, c'e un problema!
# 2. **Logistic Regression** - Modello semplice: pesa ogni feature e decide. Come una bilancia.
# 3. **Random Forest** - 100 "alberi decisionali" che votano insieme. Come una giuria.
# 4. **Gradient Boosting** - Alberi che imparano dagli errori dei precedenti. Spesso il migliore.
#
# Usiamo `class_weight="balanced"` per gestire lo sbilanciamento delle classi.

# CODE CELLA 1: Definizione modelli
models = {
    'Baseline (Dummy)': DummyClassifier(strategy='most_frequent', random_state=RANDOM_STATE),
    'Logistic Regression': LogisticRegression(class_weight='balanced', max_iter=1000, random_state=RANDOM_STATE),
    'Random Forest': RandomForestClassifier(n_estimators=100, class_weight='balanced', 
                                             max_depth=10, random_state=RANDOM_STATE, n_jobs=-1),
    'Gradient Boosting': GradientBoostingClassifier(n_estimators=100, max_depth=5, 
                                                     random_state=RANDOM_STATE)
}

print('Modelli definiti:')
for name in models:
    print(f'  - {name}')

# MARKDOWN: ### 8.1 Cross-Validation (Validazione Incrociata)
# Prima di valutare sul test set, facciamo una **cross-validation a 5 fold** sul training set.
# Come funziona: dividiamo il training in 5 parti. Per 5 volte, usiamo 4 parti per allenare
# e 1 per validare. Poi facciamo la media dei risultati. Questo ci da una stima piu affidabile.

# CODE CELLA 2: Cross-Validation
print('Cross-Validation (5-fold) sul Training Set...')
print('=' * 65)

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
cv_results = {}

for name, model in models.items():
    scores = cross_val_score(model, X_train_scaled, y_train, cv=cv, scoring='f1')
    cv_results[name] = scores
    print(f'{name:25s}: F1 = {scores.mean():.4f} (+/- {scores.std():.4f})')

print()
print('(F1-Score: metrica che bilancia Precision e Recall, va da 0 a 1)')
