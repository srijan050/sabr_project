from sabr_model import SABRModel

# 1. Initialize the SABR model with a set of parameters
sabr = SABRModel(alpha=0.2, beta=0.5, rho=-0.3, sigma0=0.25)
print("Initialized Model:")
print(sabr)

# 2. Define option parameters
F = 0.03   # 3% forward rate
K = 0.035  # 3.5% strike rate
T = 0.5    # 6 months to maturity

# 3. Calculate implied volatility and price
vol = sabr.implied_volatility(F, K, T)
price = sabr.price(F, K, T, 'call')

print(f"\nFor a {T*12:.0f}-month option with strike {K*100:.1f}%:")
print(f"  SABR Implied Volatility: {vol*100:.2f}%")
print(f"  Call Option Price: {price:.6f}")