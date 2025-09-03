import numpy as np
from scipy.stats import norm

from .core import sabr_implied_volatility

def sabr_option_price(F, K, T, alpha, beta, rho, sigma0, option_type='call'):
    """
    Price European options using SABR implied volatility in the Black-Scholes formula.

    Parameters:
    -----------
    F : float
        Forward rate
    K : float
        Strike rate
    T : float
        Time to maturity
    alpha, beta, rho, sigma0 : float
        SABR parameters
    option_type : str
        'call' or 'put'

    Returns:
    --------
    float
        Option price
    """
    # Step 1: Get the SABR implied volatility.
    vol = sabr_implied_volatility(F, K, T, alpha, beta, rho, sigma0)
    
    # Step 2: Use the volatility in the Black-Scholes formula.
    if vol <= 0 or T <= 0:
        if option_type == 'call':
            return max(F - K, 0)
        else:
            return max(K - F, 0)
    
    d1 = (np.log(F / K) + 0.5 * vol**2 * T) / (vol * np.sqrt(T))
    d2 = d1 - vol * np.sqrt(T)
    
    if option_type == 'call':
        price = F * norm.cdf(d1) - K * norm.cdf(d2)
    elif option_type == 'put':
        price = K * norm.cdf(-d2) - F * norm.cdf(-d1)
    else:
        raise ValueError("option_type must be 'call' or 'put'")
        
    return price