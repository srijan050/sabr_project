import numpy as np
import matplotlib.pyplot as plt
from sabr_model import SABRModel

# Model and market parameters
sabr = SABRModel(alpha=0.4, beta=0.5, rho=-0.6, sigma0=0.25)
F = 0.03
T = 1.0
strikes = np.linspace(0.015, 0.05, 20)

# Calculate vols for the smile
vols = [sabr.implied_volatility(F, K, T) for K in strikes]

# Plotting
plt.figure(figsize=(10, 6))
plt.plot(strikes * 100, [v * 100 for v in vols], 'bo-', label=f'SABR Smile (T={T}yr)')
plt.title(f'SABR Volatility Smile for {F*100:.1f}% Forward Rate')
plt.xlabel('Strike (%)')
plt.ylabel('Implied Volatility (%)')
plt.grid(True)
plt.legend()
plt.show()