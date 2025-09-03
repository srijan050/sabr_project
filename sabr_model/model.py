from .core import sabr_implied_volatility
from .pricing import sabr_option_price
from .calibration import SABRCalibrator
from .simulation import simulate_sabr_paths

class SABRModel:
    """
    This class holds the SABR parameters (alpha, beta, rho, sigma0)
    and provides methods for pricing and volatility calculations.

    Parameters:
    -----------
    alpha : float
        The volatility of volatility parameter (α > 0).
    beta : float
        The CEV exponent, controlling the backbone shape (0 ≤ β ≤ 1).
    rho : float
        The correlation between the forward and volatility processes (-1 ≤ ρ ≤ 1).
    sigma0 : float
        The initial level of volatility (σ₀ > 0).
    """
    def __init__(self, alpha: float, beta: float, rho: float, sigma0: float):
        # Parameter validation upon initialization
        if not alpha > 0:
            raise ValueError("alpha must be positive.")
        if not 0 <= beta <= 1:
            raise ValueError("beta must be between 0 and 1.")
        if not -1 <= rho <= 1:
            raise ValueError("rho must be between -1 and 1.")
        if not sigma0 > 0:
            raise ValueError("sigma0 must be positive.")

        self.alpha = alpha
        self.beta = beta
        self.rho = rho
        self.sigma0 = sigma0

    def implied_volatility(self, F: float, K: float, T: float) -> float:
        """Calculate the SABR implied volatility for a given option."""
        return sabr_implied_volatility(
            F, K, T, self.alpha, self.beta, self.rho, self.sigma0
        )

    def price(self, F: float, K: float, T: float, option_type: str = 'call') -> float:
        """Price a European option using the SABR model."""
        return sabr_option_price(
            F, K, T, self.alpha, self.beta, self.rho, self.sigma0, option_type
        )
    
    def calibrate(self, market_data: list, fixed_beta: float = None) -> bool:
        """
        Calibrates the model parameters to fit market data.

        This method uses the SABRCalibrator to find the optimal parameters
        and, if successful, updates the model's internal parameters.

        Parameters:
        -----------
        market_data : list of dicts
            A list containing market data for multiple options.
        fixed_beta : float, optional
            If provided, the beta parameter will be held fixed during
            calibration, and only alpha and rho will be optimized.

        Returns:
        --------
        bool
            True if calibration was successful, False otherwise.
        """
        calibrator = SABRCalibrator(beta=fixed_beta)
        success = calibrator.calibrate(market_data)

        if success:
            # Update the model's own parameters with the calibrated values
            self.alpha = calibrator.best_params['alpha']
            self.beta = calibrator.best_params['beta']
            self.rho = calibrator.best_params['rho']
            print("Calibration successful. Model parameters updated.")
            print(self) # Print the new model state
            return True
        else:
            print("Calibration failed.")
            return False
        
    def monte_carlo_paths(self, F0: float, T: float, n_paths: int = 1000, n_steps: int = 100):
        """
        Generate Monte Carlo paths for the forward rate and volatility.

        This is a convenience wrapper around the simulation engine, using the
        model's stored parameters.
        """
        return simulate_sabr_paths(
            F0, T, self.alpha, self.beta, self.rho, self.sigma0,
            n_paths, n_steps
        )
    
    def __repr__(self):
        """Provides a clean string representation of the model object."""
        return (f"SABRModel(alpha={self.alpha:.4f}, beta={self.beta:.4f}, "
                f"rho={self.rho:.4f}, sigma0={self.sigma0:.4f})")
        