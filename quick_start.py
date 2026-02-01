"""
Script de démarrage rapide - Exécute une version simplifiée du projet
"""
import numpy as np
import pandas as pd
from scipy.integrate import odeint
import matplotlib.pyplot as plt

print("="*60)
print("PROJET ML - ARIMA vs LSTM")
print("Démo rapide")
print("="*60)

# 1. Génération données Lorenz
print("\n1. Génération des données chaotiques...")
def lorenz_system(state, t, sigma=10, rho=28, beta=8/3):
    x, y, z = state
    return [sigma * (y - x), x * (rho - z) - y, x * y - beta * z]

t = np.linspace(0, 50, 5000)
states = odeint(lorenz_system, [1.0, 1.0, 1.0], t)
data = states[:, 0]
print(f"   ✓ {len(data)} points générés")

# 2. Visualisation rapide
print("\n2. Visualisation...")
plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.plot(t[:500], data[:500], linewidth=0.8)
plt.title('Série temporelle (Lorenz X)', fontweight='bold')
plt.xlabel('Temps')
plt.ylabel('X')
plt.grid(True, alpha=0.3)

plt.subplot(1, 2, 2)
plt.plot(states[:, 0], states[:, 2], linewidth=0.5, alpha=0.7)
plt.title('Attracteur de Lorenz (X-Z)', fontweight='bold')
plt.xlabel('X')
plt.ylabel('Z')
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('demo_lorenz.png', dpi=150, bbox_inches='tight')
print("   ✓ Graphique sauvegardé: demo_lorenz.png")

# 3. Statistiques
print("\n3. Statistiques descriptives:")
print(f"   Moyenne: {np.mean(data):.3f}")
print(f"   Écart-type: {np.std(data):.3f}")
print(f"   Min: {np.min(data):.3f}")
print(f"   Max: {np.max(data):.3f}")

# 4. Split train/test
train_size = int(len(data) * 0.8)
train_data = data[:train_size]
test_data = data[train_size:]
print(f"\n4. Split des données:")
print(f"   Train: {len(train_data)} points ({len(train_data)/len(data)*100:.0f}%)")
print(f"   Test: {len(test_data)} points ({len(test_data)/len(data)*100:.0f}%)")

print("\n" + "="*60)
print("✓ Démo terminée!")
print("="*60)
print("\nPour le projet complet, ouvrir:")
print("  jupyter notebook notebook_comparaison_arima_lstm.ipynb")
print("\nDocumentation entretien:")
print("  PRESENTATION_ENTRETIEN.md")
