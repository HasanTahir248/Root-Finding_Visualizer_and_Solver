"""
Function parser with safe evaluation
"""

import numpy as np
import math

class FunctionParser:
    """Safe function parser"""
    
    SAFE_ENV = {
        'np': np,
        'sin': np.sin,
        'cos': np.cos,
        'tan': np.tan,
        'exp': np.exp,
        'log': np.log,
        'log10': np.log10,
        'sqrt': np.sqrt,
        'abs': np.abs,
        'pi': np.pi,
        'e': np.e,
        'pow': pow,
        'math': math,
        'arcsin': np.arcsin,
        'arccos': np.arccos,
        'arctan': np.arctan,
        'sinh': np.sinh,
        'cosh': np.cosh,
        'tanh': np.tanh
    }
    
    def parse(self, expression):
        """
        Parse string expression into callable function
        
        Args:
            expression: string like 'x**3 - 4*x - 9'
            
        Returns:
            callable function f(x)
        """
        expr = expression.strip()
        if not expr:
            raise ValueError("Empty expression")
        
        try:
            code = compile(expr, '<string>', 'eval')
        except SyntaxError as e:
            raise ValueError(f"Syntax error in expression: {e}")
        
        def f(x):
            local_env = {'x': x}
            local_env.update(self.SAFE_ENV)
            try:
                return eval(code, {'__builtins__': {}}, local_env)
            except Exception as e:
                raise ValueError(f"Error evaluating function: {e}")
        
        # Test function
        try:
            test_val = f(1.0)
            if not isinstance(test_val, (int, float, np.number)):
                raise ValueError("Function must return numeric value")
        except Exception as e:
            raise ValueError(f"Function test failed: {e}")
        
        return f
