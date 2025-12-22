"""
Factory for creating root-finding method instances
"""

from src.core.base_method import RootFindingMethod
import math

class BisectionMethod(RootFindingMethod):
    """Bisection method implementation"""
    
    def get_name(self): # pyright: ignore[reportIncompatibleMethodOverride]
        return "Bisection"
    
    def solve(self, f, params):
        a, b = params['a'], params['b']
        tol = params.get('tolerance', self.tolerance)
        max_iter = params.get('max_iter', self.max_iterations)
        
        fa = f(a)
        fb = f(b)
        
        if fa * fb > 0:
            raise ValueError('Function must have opposite signs at interval endpoints')
        
        iterations = []
        c = a
        error = abs(b - a)
        
        for i in range(1, max_iter + 1):
            c = (a + b) / 2.0
            fc = f(c)
            error = abs(b - a) / 2
            
            iterations.append({
                'iter': i,
                'a': a,
                'b': b,
                'c': c,
                'f(c)': fc,
                'error': error
            })
            
            if abs(fc) < tol or error < tol:
                return {
                    'root': c, 
                    'iterations': iterations,
                    'converged': True,
                    'iterations_count': i,
                    'final_error': error,
                    'message': 'Converged'
                }
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
        
        return {
            'root': c, 
            'iterations': iterations,
            'converged': False,
            'iterations_count': max_iter,
            'final_error': error,
            'message': 'Max iterations reached'
        }


class FalsePositionMethod(RootFindingMethod):
    """False Position (Regula Falsi) method"""
    
    def get_name(self):
        return "False Position"
    
    def solve(self, f, params):
        a, b = params['a'], params['b']
        tol = params.get('tolerance', self.tolerance)
        max_iter = params.get('max_iter', self.max_iterations)
        
        fa = f(a)
        fb = f(b)
        
        if fa * fb > 0:
            raise ValueError('Function must have opposite signs at interval endpoints')
        
        iterations = []
        c = a
        error = abs(b - a)
        
        for i in range(1, max_iter + 1):
            c_old = c
            # Avoid division by zero
            denom = fb - fa
            if abs(denom) < 1e-15:
                break
                
            c = (a * fb - b * fa) / denom
            fc = f(c)
            error = abs(c - c_old) if i > 1 else abs(b - a)
            
            iterations.append({
                'iter': i,
                'a': a,
                'b': b,
                'c': c,
                'f(c)': fc,
                'error': error
            })
            
            if abs(fc) < tol or error < tol:
                return {
                    'root': c, 
                    'iterations': iterations,
                    'converged': True,
                    'iterations_count': i,
                    'final_error': error,
                    'message': 'Converged'
                }
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
        
        return {
            'root': c, 
            'iterations': iterations,
            'converged': False,
            'iterations_count': len(iterations),
            'final_error': error,
            'message': 'Max iterations reached'
        }


class NewtonRaphsonMethod(RootFindingMethod):
    """Newton-Raphson method with numerical derivative"""
    
    def get_name(self):
        return "Newton-Raphson"
    
    def solve(self, f, params):
        x = params['x0']
        tol = params.get('tolerance', self.tolerance)
        max_iter = params.get('max_iter', self.max_iterations)
        h = 1e-8
        
        iterations = []
        error = tol * 10
        
        for i in range(1, max_iter + 1):
            fx = f(x)
            # Numerical derivative
            dfx = (f(x + h) - f(x - h)) / (2 * h)
            
            if abs(dfx) < 1e-12:
                # Derivative too small
                return {
                    'root': x,
                    'iterations': iterations,
                    'converged': False,
                    'iterations_count': i,
                    'final_error': error,
                    'message': 'Derivative zero'
                }
            
            x_new = x - fx / dfx
            error = abs(x_new - x)
            
            iterations.append({
                'iter': i,
                'x': x,
                'f(x)': fx,
                "f'(x)": dfx,
                'error': error
            })
            
            if error < tol or abs(fx) < tol:
                return {
                    'root': x_new, 
                    'iterations': iterations,
                    'converged': True,
                    'iterations_count': i,
                    'final_error': error,
                    'message': 'Converged'
                }
            
            x = x_new
        
        return {
            'root': x, 
            'iterations': iterations,
            'converged': False,
            'iterations_count': max_iter,
            'final_error': error,
            'message': 'Max iterations reached'
        }


class FixedPointMethod(RootFindingMethod):
    """Fixed-point iteration method"""
    
    def get_name(self):
        return "Fixed Point"
    
    def solve(self, f, params):
        from src.utils.function_parser import FunctionParser
        
        x = params['x0']
        tol = params.get('tolerance', self.tolerance)
        max_iter = params.get('max_iter', self.max_iterations)
        
        # Parse g(x) function
        parser = FunctionParser()
        try:
            g = parser.parse(params.get('g_function', 'x'))
        except:
             raise ValueError("Invalid g(x) function")
        
        iterations = []
        error = tol * 10
        
        for i in range(1, max_iter + 1):
            try:
                x_new = g(x)
            except (OverflowError, ValueError):
                return {
                    'root': x,
                    'iterations': iterations,
                    'converged': False,
                    'iterations_count': i,
                    'final_error': error,
                    'message': 'Calculation error (Divergence?)'
                }
                
            error = abs(x_new - x)
            
            iterations.append({
                'iter': i,
                'x': x,
                'g(x)': x_new,
                'error': error
            })
            
            if error < tol:
                return {
                    'root': x_new, 
                    'iterations': iterations,
                    'converged': True,
                    'iterations_count': i,
                    'final_error': error,
                    'message': 'Converged'
                }
            
            x = x_new
            
            if abs(x) > 1e10: # Divergence check
                 return {
                    'root': x,
                    'iterations': iterations,
                    'converged': False,
                    'iterations_count': i,
                    'final_error': error,
                    'message': 'Diverged'
                }
        
        return {
            'root': x, 
            'iterations': iterations,
            'converged': False,
            'iterations_count': max_iter,
            'final_error': error,
            'message': 'Max iterations reached'
        }


class MethodFactory:
    """Factory for creating method instances"""
    
    _methods = {
        'Bisection': BisectionMethod,
        'False Position': FalsePositionMethod,
        'Newton-Raphson': NewtonRaphsonMethod,
        'Fixed Point': FixedPointMethod
    }
    
    @classmethod
    def create_method(cls, method_name):
        """Create method instance by name"""
        if method_name not in cls._methods:
            raise ValueError(f"Unknown method: {method_name}")
        return cls._methods[method_name]()
    
    @classmethod
    def get_available_methods(cls):
        """Get list of available methods"""
        return list(cls._methods.keys())
