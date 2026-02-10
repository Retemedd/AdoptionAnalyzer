# 📋 Guida Setup - Progetto Analisi Adozioni Animali

## ✅ Stato Attuale

### Cosa è già installato:
- ✅ Python 3.12.10
- ✅ pip 25.0.1
- ✅ pandas 2.2.3
- ✅ numpy 2.4.2
- 🔄 scikit-learn (in installazione)
- 🔄 matplotlib (in installazione)
- 🔄 seaborn (in installazione)

### Cosa manca:
- ❌ **Dataset**: `aac_intakes_outcomes.csv`

---

## 📥 Come Scaricare il Dataset

### Opzione 1: Da Kaggle (Consigliato)
1. Vai su: https://www.kaggle.com/datasets/aaronschlegel/austin-animal-center-shelter-intakes-and-outcomes
2. Clicca su "Download" (potrebbe richiedere un account Kaggle gratuito)
3. Estrai il file ZIP
4. Copia il file `aac_intakes_outcomes.csv` nella cartella:
   ```
   C:\Users\crist\AdoptionAnalyzer\
   ```

### Opzione 2: Dataset Alternativo
Se non riesci ad accedere a Kaggle, puoi cercare "Austin Animal Center Open Data" sul sito ufficiale della città di Austin.

---

## 🚀 Come Eseguire il Notebook

### 1. Apri il Notebook in VS Code
- Clicca su `Animal_Shelter_Improved.ipynb`
- VS Code dovrebbe riconoscerlo automaticamente come Jupyter Notebook

### 2. Seleziona il Kernel Python
- In alto a destra nel notebook, clicca su "Select Kernel"
- Scegli "Python 3.12.10" (quello installato sul tuo sistema)

### 3. Esegui le Celle
- Puoi eseguire una cella alla volta cliccando sul pulsante ▶️ a sinistra
- Oppure esegui tutto con "Run All" dal menu

---

## 🔧 Verifica Installazione

Apri un terminale e esegui:

```bash
# Verifica Python
python --version

# Verifica librerie
pip list | findstr "pandas numpy scikit-learn matplotlib seaborn"

# Verifica dataset
dir aac_intakes_outcomes.csv
```

Se tutto è OK, dovresti vedere:
- Python 3.12.x
- Tutte le 5 librerie elencate
- Il file del dataset trovato

---

## ❓ Problemi Comuni

### "ModuleNotFoundError: No module named 'sklearn'"
**Soluzione**: Esegui `pip install scikit-learn`

### "FileNotFoundError: aac_intakes_outcomes.csv"
**Soluzione**: Scarica il dataset e mettilo nella cartella del progetto

### Il notebook non si apre
**Soluzione**: Installa l'estensione "Jupyter" in VS Code:
1. Ctrl+Shift+X
2. Cerca "Jupyter"
3. Installa l'estensione di Microsoft

---

## 📚 Prossimi Passi

1. ✅ Installa le librerie (fatto/in corso)
2. ⏳ Scarica il dataset
3. ⏳ Esegui il notebook cella per cella
4. ⏳ Leggi i commenti ELI5 per capire cosa fa ogni parte

---

## 💡 Suggerimenti

- **Non eseguire tutto insieme la prima volta**: Vai cella per cella per capire cosa succede
- **Leggi i commenti**: Ho aggiunto spiegazioni dettagliate in italiano
- **Controlla i grafici**: Il notebook crea visualizzazioni che ti aiutano a capire i dati
- **Salva spesso**: Ctrl+S per salvare il tuo lavoro

---

Buon lavoro! 🐾
