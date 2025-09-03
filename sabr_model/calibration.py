import numpy as np
from scipy.optimize import minimize
from .core import sabr_implied_volatility

class SABRCalibrator:
    """
    Calibrates SABR parameters to market implied volatility data.
    
    This class solves the inverse problem: given market volatilities, it finds
    the SABR parameters (α, β, ρ) that best fit the data using non-linear
    least squares optimization.
    """
    def __init__(self, beta: float = None):
        """
        Initializes the calibrator. Optionally fixes the beta parameter.
        
        Parameters:
        -----------
        beta : float, optional
            If provided, the beta parameter will be held fixed during calibration.
            If None, beta will be a free parameter to be calibrated.
        """
        self.beta = beta
        self.best_params = None
        self.min_error = float('inf')

    def _objective_function(self, params, market_data):
        """
        The objective function to be minimized. Calculates the squared error
        between model and market volatilities.
        """
        if self.beta is None: # Beta is a free parameter
            alpha, beta, rho = params
        else: # Beta is fixed
            alpha, rho = params
            beta = self.beta

        # Constrain parameters to valid ranges during optimization
        if not (0.01 < alpha < 2.0 and 0.01 < beta < 0.99 and -0.99 < rho < 0.99):
            return 1e10 # Return a large error for invalid parameters
        
        total_error = 0
        
        for vol in market_data:
            model_vol = sabr_implied_volatility(
                vol['forward'], vol['strike'], vol['maturity'],
                alpha, beta, rho, vol['sigma0']
            )
            error = (model_vol - vol['market_vol']) ** 2
            total_error += error
            
        return total_error / len(market_data)

    def calibrate(self, market_data, initial_guess=None):
        """
        Executes the calibration process.
        
        Parameters:
        -----------
        market_data : list of dicts
            A list where each dict contains market data for one option:
            {'forward', 'strike', 'maturity', 'market_vol', 'sigma0'}
        initial_guess : list, optional
            An initial guess for the parameters [alpha, beta, rho] or [alpha, rho].
        """
        if self.beta is None: # Calibrating alpha, beta, rho
            bounds = [(0.01, 2.0), (0.01, 0.99), (-0.99, 0.99)]
            x0 = initial_guess or [0.2, 0.5, -0.3]
        else: # Calibrating alpha, rho (beta is fixed)
            bounds = [(0.01, 2.0), (-0.99, 0.99)]
            x0 = initial_guess or [0.2, -0.3]

        result = minimize(
            self._objective_function,
            x0,
            args=(market_data,),
            bounds=bounds,
            method='L-BFGS-B'
        )
        
        if result.success:
            if self.beta is None:
                self.best_params = {
                    'alpha': result.x[0], 'beta': result.x[1], 'rho': result.x[2]
                }
            else:
                self.best_params = {
                    'alpha': result.x[0], 'beta': self.beta, 'rho': result.x[1]
                }
            self.min_error = result.fun
            return True
        else:
            self.best_params = None
            self.min_error = float('inf')
            return False