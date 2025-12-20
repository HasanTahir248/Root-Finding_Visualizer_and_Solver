"""
Base class for root-finding methods
Defines common interface
"""

from abc import ABC, abstractmethod

class RootFindingMethod(ABC):
    """Abstract base class for all root-finding methods"""
    
    def __init__(self, tolerance=1e-6, max_iterations=100):
        self.tolerance = tolerance
        self.max_iterations = max_iterations
    
    @abstractmethod
    def solve(self, f, params):
        """
        Solve for root of function f
        
        Args:
            f: callable function
            params: dict with method-specific parameters
            
        Returns:
            dict with 'root' and 'iterations' keys
        """
        pass
    
    @abstractmethod
    def get_name(self):
        """Return method name"""
        pass