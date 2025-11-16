"""
Input Panel Component
Handles user input for function and parameters
"""

import tkinter as tk
from tkinter import ttk

class InputPanel(ttk.Frame):
    """Panel for entering function and method parameters"""
    
    def __init__(self, parent, calculate_callback):
        super().__init__(parent)
        self.calculate_callback = calculate_callback
        self.create_widgets()
    
    def create_widgets(self):
        """Create input controls"""
        # Function input
        ttk.Label(self, text="Function f(x):", style='Header.TLabel').pack(anchor='w', pady=(0, 5))
        
        self.func_entry = ttk.Entry(self, font=('Consolas', 10))
        self.func_entry.pack(fill='x', pady=(0, 15))
        self.func_entry.insert(0, 'x**3 - 4*x - 9')
        
        # Method selection
        ttk.Label(self, text="Method:", style='Header.TLabel').pack(anchor='w', pady=(0, 5))
        
        self.method_var = tk.StringVar(value='All')
        methods_frame = ttk.Frame(self)
        methods_frame.pack(fill='x', pady=(0, 15))
        
        methods = ['All', 'Bisection', 'False Position', 'Newton-Raphson', 'Fixed Point']
        for method in methods:
            ttk.Radiobutton(methods_frame, text=method, variable=self.method_var,
                          value=method).pack(anchor='w')
        
        # Parameters in a grid
        params_frame = ttk.LabelFrame(self, text="Parameters", padding=10)
        params_frame.pack(fill='x', pady=(0, 15))
        
        # Interval [a, b]
        ttk.Label(params_frame, text="Interval [a, b]:").grid(row=0, column=0, sticky='w', pady=5)
        
        interval_frame = ttk.Frame(params_frame)
        interval_frame.grid(row=0, column=1, sticky='ew', pady=5)
        
        self.a_entry = ttk.Entry(interval_frame, width=10)
        self.a_entry.pack(side='left', padx=2)
        self.a_entry.insert(0, '2')
        
        ttk.Label(interval_frame, text="to").pack(side='left', padx=5)
        
        self.b_entry = ttk.Entry(interval_frame, width=10)
        self.b_entry.pack(side='left', padx=2)
        self.b_entry.insert(0, '3')
        
        # Initial guess x0
        ttk.Label(params_frame, text="Initial guess (x₀):").grid(row=1, column=0, sticky='w', pady=5)
        self.x0_entry = ttk.Entry(params_frame, width=10)
        self.x0_entry.grid(row=1, column=1, sticky='w', pady=5)
        self.x0_entry.insert(0, '2.5')
        
        # Tolerance
        ttk.Label(params_frame, text="Tolerance:").grid(row=2, column=0, sticky='w', pady=5)
        self.tol_entry = ttk.Entry(params_frame, width=10)
        self.tol_entry.grid(row=2, column=1, sticky='w', pady=5)
        self.tol_entry.insert(0, '1e-6')
        
        # Max iterations
        ttk.Label(params_frame, text="Max iterations:").grid(row=3, column=0, sticky='w', pady=5)
        self.max_iter_entry = ttk.Entry(params_frame, width=10)
        self.max_iter_entry.grid(row=3, column=1, sticky='w', pady=5)
        self.max_iter_entry.insert(0, '50')
        
        params_frame.columnconfigure(1, weight=1)
        
        # Fixed point g(x)
        ttk.Label(self, text="Fixed-point g(x):").pack(anchor='w', pady=(0, 5))
        self.g_entry = ttk.Entry(self, font=('Consolas', 10))
        self.g_entry.pack(fill='x', pady=(0, 15))
        self.g_entry.insert(0, '(x**3 - 9)/4')
        
        # Action buttons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill='x', pady=10)
        
        ttk.Button(btn_frame, text="▶ Calculate", style='Primary.TButton',
                  command=self.calculate_callback).pack(fill='x', pady=2)
        
        ttk.Button(btn_frame, text="⟲ Reset", command=self.reset).pack(fill='x', pady=2)
        
        # Quick examples
        ttk.Label(self, text="Quick Examples:", style='Header.TLabel').pack(anchor='w', pady=(15, 5))
        
        examples = [
            ("Cubic", "x**3 - 4*x - 9"),
            ("Exponential", "np.exp(-x) - x"),
            ("Trigonometric", "x*np.sin(x) - 1"),
        ]
        
        for name, expr in examples:
            ttk.Button(self, text=name, command=lambda e=expr: self.set_function(e),
                      width=15).pack(fill='x', pady=1)
    
    def get_parameters(self):
        """Get all input parameters as dictionary"""
        return {
            'function': self.func_entry.get(),
            'method': self.method_var.get(),
            'methods': ['Bisection', 'False Position', 'Newton-Raphson', 'Fixed Point'],
            'a': float(self.a_entry.get()),
            'b': float(self.b_entry.get()),
            'x0': float(self.x0_entry.get()),
            'tolerance': float(self.tol_entry.get()),
            'max_iter': int(self.max_iter_entry.get()),
            'g_function': self.g_entry.get()
        }
    
    def set_function(self, func_str):
        """Set function text"""
        self.func_entry.delete(0, tk.END)
        self.func_entry.insert(0, func_str)
    
    def reset(self):
        """Reset all inputs to defaults"""
        self.func_entry.delete(0, tk.END)
        self.func_entry.insert(0, 'x**3 - 4*x - 9')
        self.method_var.set('All')
        self.a_entry.delete(0, tk.END)
        self.a_entry.insert(0, '2')
        self.b_entry.delete(0, tk.END)
        self.b_entry.insert(0, '3')
        self.x0_entry.delete(0, tk.END)
        self.x0_entry.insert(0, '2.5')
        self.tol_entry.delete(0, tk.END)
        self.tol_entry.insert(0, '1e-6')
        self.max_iter_entry.delete(0, tk.END)
        self.max_iter_entry.insert(0, '50')
