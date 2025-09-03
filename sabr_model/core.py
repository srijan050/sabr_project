import numpy as np

def sabr_implied_volatility(F, K, T, alpha, beta, rho, atm_vol):
    """
    Calculate SABR implied volatility using a numerically stable Hagan formula.
    
    Firstly interprets the volatility input as the at-the-money
    volatility, which is the standard market convention.
    """
    # Use a small epsilon to handle the log and division
    eps = 1e-7

    # Derive the SDE parameter sigma_0 from the input ATM vol
    f_pow = F**(1 - beta)
    sde_sigma0 = atm_vol * f_pow

    log_fk = np.log(F / K)

    # Handle the ATM case by recognizing it's a limit where z -> 0
    if abs(log_fk) < eps:
        term1 = (1 - beta)**2 / 24 * sde_sigma0**2 / f_pow**2
        term2 = rho * beta * alpha * sde_sigma0 / (4 * f_pow)
        term3 = (2 - 3 * rho**2) / 24 * alpha**2
        return atm_vol * (1 + (term1 + term2 + term3) * T)

    # Full formula for the non-ATM case
    fk_beta = (F * K)**((1 - beta) / 2)
    z = alpha * fk_beta / sde_sigma0 * log_fk

    sqrt_term = np.sqrt(1 - 2 * rho * z + z**2)
    chi_z = np.log((sqrt_term + z - rho) / (1 - rho))
    
    z_over_chi_z = z / chi_z

    # Main formula part
    part1_denom = fk_beta * (1 + (1 - beta)**2 / 24 * log_fk**2 + (1 - beta)**4 / 1920 * log_fk**4)
    main_term = sde_sigma0 * z_over_chi_z / part1_denom

    # Time correction part
    term1 = (1 - beta)**2 / (24 * (F * K)**(1 - beta)) * sde_sigma0**2
    term2 = rho * beta * alpha / (4 * fk_beta) * sde_sigma0
    term3 = (2 - 3 * rho**2) / 24 * alpha**2
    
    time_correction = 1 + (term1 + term2 + term3) * T

    return main_term * time_correction