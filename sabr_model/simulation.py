import numpy as np

def simulate_sabr_paths(
    F0: float, T: float, alpha: float, beta: float, rho: float, sigma0: float,
    n_paths: int = 1000, n_steps: int = 100
) -> tuple[np.ndarray, np.ndarray]:
    """
    Monte Carlo simulation of SABR forward rate and volatility dynamics.

    This function discretizes the SABR SDEs using an Euler-Maruyama scheme.

    Parameters:
    -----------
    F0 : float
        Initial forward rate.
    T : float
        Time horizon in years.
    alpha, beta, rho, sigma0 : float
        SABR model parameters.
    n_paths : int
        Number of simulation paths to generate.
    n_steps : int
        Number of time steps for the simulation.

    Returns:
    --------
    tuple
        A tuple containing two numpy arrays:
        - F_paths (n_paths, n_steps + 1): The simulated forward rate paths.
        - sigma_paths (n_paths, n_steps + 1): The simulated volatility paths.
    """
    dt = T / n_steps
    
    # Prepare arrays to store the simulation paths
    F_paths = np.zeros((n_paths, n_steps + 1))
    sigma_paths = np.zeros((n_paths, n_steps + 1))
    
    # Set initial conditions
    F_paths[:, 0] = F0
    sigma_paths[:, 0] = sigma0
    
    # Generate all random numbers at once for efficiency
    Z1_all = np.random.normal(size=(n_paths, n_steps))
    Z2_uncorrelated = np.random.normal(size=(n_paths, n_steps))
    
    # Create correlated shocks
    Z2_all = rho * Z1_all + np.sqrt(1 - rho**2) * Z2_uncorrelated
    
    # Main simulation loop
    for i in range(n_steps):
        # Prevent negative forward rates by using a floor
        F_curr = np.maximum(F_paths[:, i], 0.0)
        
        # Volatility cannot be negative (it's lognormal)
        sigma_curr = np.maximum(sigma_paths[:, i], 0.0)
        
        # Euler-Maruyama discretization
        dF = sigma_curr * (F_curr ** beta) * np.sqrt(dt) * Z1_all[:, i]
        dsigma = alpha * sigma_curr * np.sqrt(dt) * Z2_all[:, i]
        
        # Update paths
        F_paths[:, i + 1] = F_paths[:, i] + dF
        sigma_paths[:, i + 1] = sigma_paths[:, i] + dsigma

    # Apply a floor to the final paths to ensure positivity
    F_paths = np.maximum(F_paths, 1e-6)
    sigma_paths = np.maximum(sigma_paths, 1e-6)
        
    return F_paths, sigma_paths