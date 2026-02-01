"""
Script pour générer les données de séries temporelles
"""
import numpy as np
import pandas as pd
from scipy.integrate import odeint

# Système de Lorenz
def lorenz_system(state, t, sigma=10, rho=28, beta=8/3):
    x, y, z = state
    dx_dt = sigma * (y - x)
    dy_dt = x * (rho - z) - y
    dz_dt = x * y - beta * z
    return [dx_dt, dy_dt, dz_dt]

# Génération série Lorenz
print("Génération des données de Lorenz...")
t = np.linspace(0, 50, 5000)
initial_state = [1.0, 1.0, 1.0]
states = odeint(lorenz_system, initial_state, t)

df_lorenz = pd.DataFrame({
    'time': t,
    'x': states[:, 0],
    'y': states[:, 1],
    'z': states[:, 2]
})
df_lorenz.to_csv('data/lorenz_series.csv', index=False)
print(f"✓ Lorenz: {len(df_lorenz)} points sauvegardés")

# Génération données "réelles" simulées (température avec tendance et saisonnalité)
print("\nGénération des données réelles simulées...")
np.random.seed(42)
n_points = 2000
time_real = np.arange(n_points)

# Tendance + saisonnalité + bruit
trend = 0.01 * time_real
seasonality = 5 * np.sin(2 * np.pi * time_real / 365)
noise = np.random.normal(0, 1, n_points)
temperature = 15 + trend + seasonality + noise

df_real = pd.DataFrame({
    'time': time_real,
    'temperature': temperature
})
df_real.to_csv('data/real_data.csv', index=False)
print(f"✓ Données réelles: {len(df_real)} points sauvegardés")

print("\n✓ Toutes les données générées avec succès!")
