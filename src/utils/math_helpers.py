"""
Mathematical helper functions
"""

import numpy as np

class MathHelpers:
    """Collection of mathematical utility functions"""
    
    @staticmethod
    def numerical_derivative(f, x, h=1e-8):
        """
        Calculate numerical derivative using central difference
        
        Args:
            f: function
            x: point to evaluate
            h: step size
            
        Returns:
            approximate derivative
        """
        return (f(x + h) - f(x - h)) / (2 * h)
    
    @staticmethod
    def check_convergence_condition(g, x, h=1e-6):
        """
        Check if |g'(x)| < 1 for fixed-point iteration
        
        Args:
            g: fixed-point function
            x: point to check
            h: step size for numerical derivative
            
        Returns:
            tuple (converges, derivative_value)
        """
        dg = MathHelpers.numerical_derivative(g, x, h)
        return (abs(dg) < 1, dg)
    
    @staticmethod
    def find_sign_change_intervals(f, a, b, num_points=100):
        """
        Find intervals where function changes sign
        
        Args:
            f: function
            a, b: search range
            num_points: number of points to check
            
        Returns:
            list of (left, right) interval tuples
        """
        xs = np.linspace(a, b, num_points)
        intervals = []
        
        for i in range(len(xs) - 1):
            try:
                if f(xs[i]) * f(xs[i+1]) < 0:
                    intervals.append((xs[i], xs[i+1]))
            except:
                pass
        
        return intervals
