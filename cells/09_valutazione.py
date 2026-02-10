# MARKDOWN: ## 9. Valutazione sul Test Set
# Ora alleniamo i modelli sul training completo e li valutiamo sul test set (dati mai visti).
#
# Le metriche che usiamo:
# - **Accuracy**: quante predizioni corrette su tutte (puo essere fuorviante con classi sbilanciate)
# - **Precision**: tra quelli che il modello dice "adottato", quanti lo sono davvero?
# - **Recall**: tra quelli davvero adottati, quanti il modello li ha trovati?
# - **F1-Score**: media armonica di Precision e Recall (la metrica principale)
# - **AUC-ROC**: quanto bene il modello distingue le due classi (0.5 = random, 1.0 = perfetto)

# CODE CELLA 1: Training e valutazione
print('Valutazione su Test Set (dati mai visti)')
print('=' * 85)

test_results = {}

for name, model in models.items():
    model.fit(X_train_scaled, y_train)
    y_pred = model.predict(X_test_scaled)
    y_prob = model.predict_proba(X_test_scaled)[:, 1] if hasattr(model, 'predict_proba') else None
    
    test_results[name] = {
        'y_pred': y_pred,
        'y_prob': y_prob,
        'accuracy': accuracy_score(y_test, y_pred),
        'precision': precision_score(y_test, y_pred, zero_division=0),
        'recall': recall_score(y_test, y_pred, zero_division=0),
        'f1': f1_score(y_test, y_pred, zero_division=0),
        'roc_auc': roc_auc_score(y_test, y_prob) if y_prob is not None else 0
    }

results_df = pd.DataFrame({
    'Modello': list(test_results.keys()),
    'Accuracy': [r['accuracy'] for r in test_results.values()],
    'Precision': [r['precision'] for r in test_results.values()],
    'Recall': [r['recall'] for r in test_results.values()],
    'F1-Score': [r['f1'] for r in test_results.values()],
    'AUC-ROC': [r['roc_auc'] for r in test_results.values()]
})

print(results_df.round(4).to_string(index=False))
print('=' * 85)

best_model_name = results_df.loc[results_df['F1-Score'].idxmax(), 'Modello']
best_f1 = results_df['F1-Score'].max()
print(f'\nMiglior modello: {best_model_name} (F1 = {best_f1:.4f})')

# MARKDOWN: ### 9.1 Confronto Visuale delle Metriche

# CODE CELLA 2: Bar chart metriche
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
metrics = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
colors_list = ['#3498db', '#e74c3c', '#27ae60', '#9b59b6']

for idx, (ax, metric) in enumerate(zip(axes.flatten(), metrics)):
    values = results_df[metric].values
    bars = ax.bar(results_df['Modello'], values, color=colors_list[idx], edgecolor='black')
    ax.set_title(metric, fontsize=14, fontweight='bold')
    ax.set_ylim(0, 1.05)
    ax.tick_params(axis='x', rotation=15)
    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
                f'{val:.3f}', ha='center', fontsize=10, fontweight='bold')

plt.suptitle('Confronto Metriche tra Modelli', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.show()

# MARKDOWN: ### 9.2 Confusion Matrix
# La confusion matrix mostra nel dettaglio dove il modello sbaglia:
# - **True Negative (TN)**: correttamente predetto come NON adottato
# - **False Positive (FP)**: predetto adottato ma in realta no (falso allarme)
# - **False Negative (FN)**: predetto NON adottato ma in realta si (mancato!)
# - **True Positive (TP)**: correttamente predetto come adottato

# CODE CELLA 3: Confusion matrices
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

for idx, (name, res) in enumerate(test_results.items()):
    ax = axes[idx // 2, idx % 2]
    cm = confusion_matrix(y_test, res['y_pred'])
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax,
                xticklabels=['Non Adottato', 'Adottato'],
                yticklabels=['Non Adottato', 'Adottato'], annot_kws={'size': 14})
    ax.set_title(f"{name}\nF1={res['f1']:.3f}", fontsize=12, fontweight='bold')
    ax.set_ylabel('Valore Reale')
    ax.set_xlabel('Predizione')

plt.suptitle('Confusion Matrix per Modello', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.show()

# MARKDOWN: ### 9.3 Curve ROC
# La curva ROC mostra il trade-off tra True Positive Rate e False Positive Rate.
# Piu la curva si avvicina all'angolo in alto a sinistra, meglio e.
# L'area sotto la curva (AUC) riassume la performance: 0.5 = random, 1.0 = perfetto.

# CODE CELLA 4: Curve ROC
plt.figure(figsize=(10, 8))
colors_roc = ['#3498db', '#e74c3c', '#27ae60', '#9b59b6']

for (name, res), color in zip(test_results.items(), colors_roc):
    if res['y_prob'] is not None:
        fpr, tpr, _ = roc_curve(y_test, res['y_prob'])
        plt.plot(fpr, tpr, color=color, linewidth=2, 
                 label=f"{name} (AUC={res['roc_auc']:.3f})")

plt.plot([0, 1], [0, 1], 'k--', linewidth=1, label='Random (AUC=0.500)')
plt.xlabel('False Positive Rate', fontsize=12)
plt.ylabel('True Positive Rate', fontsize=12)
plt.title('Curve ROC - Confronto Modelli', fontsize=14, fontweight='bold')
plt.legend(loc='lower right', fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
