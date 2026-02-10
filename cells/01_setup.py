# MARKDOWN: ## 1. Setup - Importazione Librerie
# Importiamo tutto quello che ci serve:
# - **pandas/numpy**: per manipolare i dati (tabelle, calcoli)
# - **matplotlib/seaborn**: per fare grafici
# - **sklearn**: la libreria di Machine Learning (modelli, metriche, preprocessing)

# CODE:
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, confusion_matrix, roc_auc_score, 
                             roc_curve, classification_report)

import warnings
warnings.filterwarnings('ignore')

plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 11

RANDOM_STATE = 42
np.random.seed(RANDOM_STATE)

print('Librerie importate correttamente!')
