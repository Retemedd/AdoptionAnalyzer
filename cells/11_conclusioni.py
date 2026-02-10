# MARKDOWN: ## 11. Riepilogo e Conclusioni
#
# ### Cosa abbiamo fatto
# 1. Caricato e pulito il dataset dell'Austin Animal Center (~75.000 cani e gatti)
# 2. Definito il target: **adottato entro 90 giorni** (si/no)
# 3. Esplorato i dati per capire quali fattori influenzano l'adozione
# 4. Creato 18 feature numeriche a partire dai dati grezzi
# 5. Allenato e confrontato 4 modelli di classificazione
# 6. Interpretato i risultati per capire cosa conta di piu
#
# ### Fattori che FAVORISCONO l'adozione entro 3 mesi
# - Essere un **cucciolo/gattino** (< 6 mesi)
# - Essere **sterilizzato** (Neutered/Spayed)
# - Essere in **condizione normale** al momento dell'ingresso
# - Essere un **cane** (leggermente favorito rispetto ai gatti)
#
# ### Fattori che SFAVORISCONO l'adozione entro 3 mesi
# - Essere **malato** o **ferito**
# - Essere **anziano** (> 10 anni)
# - Essere stato portato per **richiesta di eutanasia**
# - Essere **intero** (non sterilizzato)
#
# ### Applicazioni pratiche
# Il rifugio potrebbe usare questo modello per:
# - **Identificare precocemente** gli animali a rischio di lunga permanenza
# - **Concentrare le risorse promozionali** sugli animali con bassa probabilita di adozione
# - **Pianificare campagne mirate** (es. "Adotta un Senior", sconti per animali adulti)
#
# ### Limiti del modello
# - I dati sono specifici di **Austin, Texas** - i risultati potrebbero essere diversi altrove
# - Non abbiamo informazioni sul **comportamento** dell'animale (aggressivita, socialita)
# - Il modello non considera fattori **esterni** (economia, stagionalita, campagne pubblicitarie)

# MARKDOWN: ---
# ### Bibliografia
# 1. **Dataset**: Austin Animal Center Shelter Intakes and Outcomes - Kaggle
# 2. **Scikit-learn**: Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. JMLR.
# 3. **ISLR**: James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). An Introduction to Statistical Learning. Springer.
# 4. Protopopova, A., & Wynne, C. D. L. (2014). Adopter perceptions of animal temperament. Anthrozoos, 27(3), 435-449.
# 5. Svoboda, H. J., & Hoffman, C. L. (2015). Investigating the role of coat colour, age, and sex on the time to adoption. Open Veterinary Science Journal, 9(1), 1-6.
