"""
Data structure for iteration information
"""

from dataclasses import dataclass
from typing import Optional

@dataclass
class IterationData:
    """Stores data for a single iteration"""
    
    iteration: int
    x_value: float
    f_value: float
    error: float
    a: Optional[float] = None
    b: Optional[float] = None
    derivative: Optional[float] = None
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'iter': self.iteration,
            'x': self.x_value,
            'f(x)': self.f_value,
            'error': self.error,
            'a': self.a,
            'b': self.b,
            "f'(x)": self.derivative
        }