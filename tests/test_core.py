import unittest
from sabr_model.core import sabr_implied_volatility

class TestCoreSABR(unittest.TestCase):
    """
    Unit tests for the core SABR volatility calculation.
    """
    def test_atm_volatility(self):
        """
        Test the SABR formula for a known At-The-Money (ATM) case.
        """
        F = 0.03
        K = 0.03
        T = 0.5
        alpha = 0.2
        beta = 0.5
        rho = -0.3
        atm_vol = 0.25
        
        expected_vol = 0.25021
        
        model_vol = sabr_implied_volatility(F, K, T, alpha, beta, rho, atm_vol)
        self.assertAlmostEqual(model_vol, expected_vol, places=5)

    def test_otm_volatility(self):
        """
        Test the SABR formula for a known Out-of-The-Money (OTM) case.
        """
        F = 0.03
        K = 0.035
        T = 0.5
        alpha = 0.2
        beta = 0.5
        rho = -0.3
        atm_vol = 0.25

        expected_vol = 0.23666

        model_vol = sabr_implied_volatility(F, K, T, alpha, beta, rho, atm_vol)
        self.assertAlmostEqual(model_vol, expected_vol, places=5)

if __name__ == '__main__':
    unittest.main()