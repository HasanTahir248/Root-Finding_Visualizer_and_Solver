"""
Data structure for method results
"""

from dataclasses import dataclass
from typing import List, Optional
from src.models.iteration_data import IterationData

@dataclass
class ResultData:
    """Stores complete results for a method"""
    
    method_name: str
    root: float
    iterations: List[IterationData]
    converged: bool
    final_error: float
    execution_time: float
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'method': self.method_name,
            'root': self.root,
            'converged': self.converged,
            'final_error': self.final_error,
            'execution_time': self.execution_time,
            'iteration_count': len(self.iterations),
            'iterations': [it.to_dict() for it in self.iterations]
        }