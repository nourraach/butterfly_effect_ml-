# Projet ML — Modélisation et validation expérimentale

> Comparaison de modèles statistiques (ARIMA) et neuronaux (LSTM) pour la prédiction de séries temporelles chaotiques

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)

**Période**: Juin-Août 2025

## 📋 Description

Ce projet compare les performances de deux approches de modélisation de séries temporelles :
- **ARIMA** (AutoRegressive Integrated Moving Average) : approche statistique classique
- **LSTM** (Long Short-Term Memory) : réseau de neurones récurrent

L'étude porte sur des séries temporelles issues du **système de Lorenz**, un système dynamique chaotique déterministe.

## 🎯 Objectifs

1. Générer et analyser des séries temporelles chaotiques (système de Lorenz)
2. Implémenter et entraîner des modèles ARIMA et LSTM
3. Comparer les performances avec métriques multiples (MSE, MAE, R²)
4. Visualiser et analyser les résultats
5. Évaluer les forces et faiblesses de chaque approche

## 🛠️ Technologies

- **Python 3.8+**
- **PyTorch** : implémentation du modèle LSTM
- **Statsmodels** : modèle ARIMA
- **NumPy** : calculs numériques
- **Pandas** : manipulation de données
- **Matplotlib/Seaborn** : visualisations
- **SciPy** : intégration numérique (système de Lorenz)
- **Scikit-learn** : métriques d'évaluation et normalisation

## 📁 Structure du projet

```
.
├── README.md                               # Documentation
├── requirements.txt                        # Dépendances Python
├── notebook_comparaison_arima_lstm.ipynb  # Notebook principal
├── generate_data.py                        # Script de génération de données
├── quick_start.py                          # Démo rapide
├── test_installation.py                    # Test des dépendances
└── data/
    ├── lorenz_series.csv                   # Données Lorenz (5000 points)
    └── real_data.csv                       # Données simulées (2000 points)
```

## 🚀 Installation et utilisation

### Installation

```bash
# Cloner le repository
git clone https://github.com/username/projet-ml-arima-lstm.git
cd projet-ml-arima-lstm

# Installer les dépendances
pip install -r requirements.txt

# Tester l'installation
python test_installation.py
```

### Démarrage rapide

```bash
# Générer les données
python generate_data.py

# Lancer une démo rapide (2 minutes)
python quick_start.py

# Ouvrir le notebook principal
jupyter notebook notebook_comparaison_arima_lstm.ipynb
```

## 📊 Contenu du notebook

Le notebook `notebook_comparaison_arima_lstm.ipynb` contient :

1. **Génération de données** : Système de Lorenz via intégration numérique
2. **Visualisations** : Séries temporelles, attracteur, autocorrélation
3. **Prétraitement** : Split train/test (80/20), normalisation
4. **Modèle ARIMA** : ARIMA(5,1,2) avec analyse ACF/PACF
5. **Modèle LSTM** : Architecture 2 couches, 64 unités cachées
6. **Comparaison** : Métriques (MSE, MAE, R²) et visualisations
7. **Analyse** : Forces/faiblesses de chaque approche

## 📈 Résultats

| Métrique | ARIMA | LSTM | Meilleur |
|----------|-------|------|----------|
| **MSE** | ~15-25 | ~8-15 | 🏆 LSTM |
| **MAE** | ~3-4 | ~2-3 | 🏆 LSTM |
| **R²** | ~0.6-0.7 | ~0.75-0.85 | 🏆 LSTM |
| **Temps d'entraînement** | ~5s | ~60-120s | 🏆 ARIMA |
| **Interprétabilité** | ✅ Haute | ❌ Faible | 🏆 ARIMA |

### Conclusions

- **LSTM** : Meilleure performance sur données chaotiques non-linéaires, capture mieux les dépendances long-terme
- **ARIMA** : Plus rapide, plus interprétable, suffisant pour séries stationnaires simples
- **Trade-off** : Complexité vs performance, temps d'entraînement vs précision

## 🎓 Concepts démontrés

- **Systèmes dynamiques chaotiques** : Sensibilité aux conditions initiales, attracteurs étranges
- **Modélisation statistique** : ARIMA, stationnarité, autocorrélation
- **Deep Learning** : LSTM, PyTorch, backpropagation through time
- **Évaluation de modèles** : Métriques multiples, validation temporelle
- **Visualisation scientifique** : Matplotlib, Seaborn

## 📚 Références

- Lorenz, E. N. (1963). "Deterministic Nonperiodic Flow". *Journal of the Atmospheric Sciences*
- Hochreiter, S., & Schmidhuber, J. (1997). "Long Short-Term Memory". *Neural Computation*
- Box, G. E. P., & Jenkins, G. M. (1970). "Time Series Analysis: Forecasting and Control"

## 👤 Auteur

Projet réalisé dans le cadre d'une étude comparative de modèles de séries temporelles (Juin-Août 2025).

## 📝 Licence

Ce projet est sous licence MIT.
