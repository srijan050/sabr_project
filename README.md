# SABR Model in Python

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)

A robust, numerically stable Python implementation of the Stochastic Alpha Beta Rho (SABR) model for pricing and modeling interest rate derivatives. This project provides a complete, object-oriented toolkit for quantitative finance applications, including calibration to market data and Monte Carlo simulation.

---

### The Problem: The Volatility Smile

The standard Black-Scholes model for option pricing assumes constant volatility, which is a significant departure from reality. In actual markets, options with different strike prices but the same maturity exhibit different implied volatilities, a phenomenon known as the **volatility smile**.



This project implements the SABR model, an industry-standard tool that captures the dynamics of the smile by treating volatility as a stochastic (random) variable. It is essential for accurately pricing and managing risk for interest rate derivatives like swaptions, caps, and floors.

---

## ✨ Key Features

* **📈 Analytical Pricing Engine**: Implements the full Hagan et al. approximation for fast and accurate implied volatility and option price calculations.
* **🎯 Market Data Calibration**: Includes a robust calibrator to find the best-fit SABR parameters (`alpha`, `beta`, `rho`) that align the model with observed market prices.
* **🎲 Monte Carlo Simulator**: Provides a flexible engine for simulating future paths of interest rates and their volatilities, useful for pricing complex exotic options.
* **🏗️ Object-Oriented Design**: A clean, intuitive `SABRModel` class acts as a user-friendly API, encapsulating the model's complexity.
* **✅ Unit Tested**: The mathematical core is verified with a suite of unit tests to ensure correctness and reliability.

---

## 🚀 Installation

To get started, clone the repository and install the required dependencies. It is highly recommended to install the package in editable mode.

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/srijan050/sabr_project.git](https://github.com/srijan050/sabr_project)
    cd sabr_project
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Install the package in editable mode:**
    This command links the package to your source code, so any changes you make are immediately available without reinstalling.
    ```bash
    pip install -e .
    ```

---

## ⚡ Quick Start

Using the library is straightforward. Here’s how to initialize the model and price a simple call option:

```python
from sabr_model import SABRModel

# 1. Initialize the SABR model with market-calibrated parameters.
# The `atm_vol` is the key volatility input.
sabr = SABRModel(alpha=0.2, beta=0.5, rho=-0.3, atm_vol=0.25)
print("Initialized Model:")
print(sabr)

# 2. Define the parameters for a specific option.
F = 0.03   # 3% forward interest rate
K = 0.035  # 3.5% strike rate
T = 0.5    # 6 months to maturity

# 3. Calculate the implied volatility and price for the option.
vol = sabr.implied_volatility(F, K, T)
price = sabr.price(F, K, T, option_type='call')

print(f"\nFor a {T*12:.0f}-month option with strike {K*100:.1f}%:")
print(f"  SABR Implied Volatility: {vol*100:.2f}%")
print(f"  Call Option Price: {price:.6f}")
````

-----

## 🛠️ Core Components

This library provides a comprehensive toolkit for working with the SABR model.

### `SABRModel`

The main user-facing class. It holds the model parameters and provides a clean interface for all major functions.

### `.calibrate(market_data)`

This powerful method on the `SABRModel` instance allows you to tune the model's parameters to fit a set of market-observed option prices or volatilities. It finds the optimal `alpha`, `beta`, and `rho` that minimize the error between the model and the market.

### `.monte_carlo_paths(F0, T)`

Generates thousands of possible future paths for the forward rate and its volatility according to the SABR stochastic differential equations. This is essential for pricing path-dependent or other exotic derivatives.

-----

## ✅ Running Tests

The project includes a suite of unit tests to verify the correctness of the mathematical core. To run the tests, navigate to the project's root directory and execute:

```bash
python -m unittest discover
```

A successful run will show an `OK` status, confirming that the implementation is working as expected.

-----