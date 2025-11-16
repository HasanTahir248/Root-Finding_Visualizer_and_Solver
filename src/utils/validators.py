"""
Input validation utilities
"""

class InputValidator:
    """Validates user inputs"""
    
    @staticmethod
    def validate_parameters(params):
        """
        Validate all input parameters
        
        Args:
            params: dict of parameters
            
        Returns:
            bool: True if valid
            
        Raises:
            ValueError: if validation fails
        """
        # Check function
        if not params.get('function'):
            raise ValueError("Function cannot be empty")
        
        # Check numeric values
        try:
            a = float(params['a'])
            b = float(params['b'])
            x0 = float(params['x0'])
            tol = float(params['tolerance'])
            max_iter = int(params['max_iter'])
        except (ValueError, KeyError) as e:
            raise ValueError(f"Invalid numeric parameter: {e}")
        
        # Check ranges
        if a >= b:
            raise ValueError("Interval: a must be less than b")
        
        if tol <= 0:
            raise ValueError("Tolerance must be positive")
        
        if max_iter <= 0:
            raise ValueError("Max iterations must be positive")
        
        if max_iter > 1000:
            raise ValueError("Max iterations too large (limit: 1000)")
        
        return True
