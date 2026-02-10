# MARKDOWN: ## 10. Interpretazione del Modello
# Ora cerchiamo di capire **perche** il modello fa certe predizioni.
# Quali feature contano di piu? Cosa favorisce o sfavorisce l'adozione?
#
# ### 10.1 Feature Importance (Random Forest)
# La feature importance ci dice quanto ogni variabile contribuisce alle decisioni del modello.
# Piu e alta, piu quella feature e importante per predire l'adozione.

# CODE CELLA 1: Feature Importance
rf_model = models['Random Forest']

importance_df = pd.DataFrame({
    'Feature': feature_columns,
    'Importance': rf_model.feature_importances_
}).sort_values('Importance', ascending=True)

plt.figure(figsize=(10, 8))
colors_imp = plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(importance_df)))
plt.barh(importance_df['Feature'], importance_df['Importance'], 
         color=colors_imp, edgecolor='black')
plt.xlabel('Importance', fontsize=12)
plt.title('Feature Importance (Random Forest)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()

print('\nTop 5 feature piu importanti:')
for i, (_, row) in enumerate(importance_df.tail(5).iloc[::-1].iterrows(), 1):
    print(f"  {i}. {row['Feature']}: {row['Importance']:.4f}")

# MARKDOWN: ### 10.2 Coefficienti della Logistic Regression
# I coefficienti ci dicono la **direzione** dell'effetto:
# - **Positivo** = aumenta la probabilita di adozione entro 90gg
# - **Negativo** = diminuisce la probabilita di adozione entro 90gg

# CODE CELLA 2: Coefficienti LR
lr_model = models['Logistic Regression']

coef_df = pd.DataFrame({
    'Feature': feature_columns,
    'Coefficiente': lr_model.coef_[0]
}).sort_values('Coefficiente')

fig, ax = plt.subplots(figsize=(10, 8))
colors_coef = ['#e74c3c' if c < 0 else '#27ae60' for c in coef_df['Coefficiente']]
ax.barh(coef_df['Feature'], coef_df['Coefficiente'], color=colors_coef, edgecolor='black')
ax.axvline(x=0, color='black', linewidth=1)
ax.set_xlabel('Coefficiente', fontsize=12)
ax.set_title('Coefficienti Logistic Regression\n(Rosso = Sfavorisce | Verde = Favorisce)', 
             fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()

print('Interpretazione:')
print('  Coefficiente POSITIVO -> Aumenta probabilita di adozione entro 90gg')
print('  Coefficiente NEGATIVO -> Diminuisce probabilita di adozione entro 90gg')
