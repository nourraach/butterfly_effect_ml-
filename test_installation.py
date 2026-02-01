"""
Script de test rapide pour vérifier l'installation
"""
print("Test des imports...")

try:
    import numpy as np
    print("✓ NumPy")
except ImportError:
    print("✗ NumPy manquant")

try:
    import pandas as pd
    print("✓ Pandas")
except ImportError:
    print("✗ Pandas manquant")

try:
    import matplotlib.pyplot as plt
    print("✓ Matplotlib")
except ImportError:
    print("✗ Matplotlib manquant")

try:
    import torch
    print(f"✓ PyTorch {torch.__version__}")
except ImportError:
    print("✗ PyTorch manquant")

try:
    from statsmodels.tsa.arima.model import ARIMA
    print("✓ Statsmodels")
except ImportError:
    print("✗ Statsmodels manquant")

try:
    from sklearn.metrics import mean_squared_error
    print("✓ Scikit-learn")
except ImportError:
    print("✗ Scikit-learn manquant")

try:
    from scipy.integrate import odeint
    print("✓ SciPy")
except ImportError:
    print("✗ SciPy manquant")

print("\n✓ Test terminé!")
print("\nPour installer les dépendances manquantes:")
print("  pip install -r requirements.txt")
