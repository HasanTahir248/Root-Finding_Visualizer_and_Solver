"""
Main GUI Window - Root-Finding Visualizer
Modern, professional interface with enhanced user experience
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.gui.input_panel import InputPanel
from src.gui.visualization_panel import VisualizationPanel
from src.gui.results_panel import ResultsPanel
from src.gui.styles import AppStyles
from src.core.method_factory import MethodFactory
from src.utils.function_parser import FunctionParser
from src.utils.validators import InputValidator
from src.models.settings import AppSettings


class RootFinderGUI:
    """Main application window with modern, professional interface"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Root-Finding Visualizer & Solver - Professional Edition")
        self.root.geometry("1400x900")
        
        # Initialize settings
        self.settings = AppSettings()
        self.method_factory = MethodFactory()
        self.function_parser = FunctionParser()
        self.validator = InputValidator()
        
        # Apply modern styling
        self._setup_styles()
        
        # Create menu bar
        self._create_menu_bar()
        
        # Create main layout
        self._create_layout()
        
        # Bind keyboard shortcuts
        self._setup_shortcuts()
        
        # Status bar
        self._create_status_bar()
        
        # Center window on screen
        self._center_window()
    
    def _setup_styles(self):
        """Apply modern theme and styles"""
        style = ttk.Style()
        
        # Use modern theme
        available_themes = style.theme_names()
        if 'clam' in available_themes:
            style.theme_use('clam')
        elif 'alt' in available_themes:
            style.theme_use('alt')
        
        # Configure custom styles
        AppStyles.configure_styles(style)
        
        # Set window background
        self.root.configure(bg=AppStyles.BG_COLOR)
    
    def _create_menu_bar(self):
        """Create application menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New Analysis", command=self._new_analysis, accelerator="Ctrl+N")
        file_menu.add_command(label="Open Example", command=self._open_example)
        file_menu.add_separator()
        file_menu.add_command(label="Export Results (CSV)", command=self._export_csv, accelerator="Ctrl+E")
        file_menu.add_command(label="Export Plot", command=self._export_plot)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit, accelerator="Ctrl+Q")
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Settings", command=self._show_settings)
        edit_menu.add_command(label="Clear All", command=self._clear_all, accelerator="Ctrl+L")
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_checkbutton(label="Show Grid", command=self._toggle_grid)
        view_menu.add_checkbutton(label="Dark Mode", command=self._toggle_dark_mode)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Compare Methods", command=self._compare_methods)
        tools_menu.add_command(label="Function Calculator", command=self._function_calculator)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="User Guide", command=self._show_help)
        help_menu.add_command(label="About Methods", command=self._about_methods)
        help_menu.add_separator()
        help_menu.add_command(label="About", command=self._show_about)
    
    def _create_layout(self):
        """Create main application layout with modern design"""
        # Main container with padding
        main_container = ttk.Frame(self.root, padding="10")
        main_container.grid(row=0, column=0, sticky='nsew')
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_container.columnconfigure(1, weight=3)
        main_container.rowconfigure(0, weight=1)
        
        # Left panel - Input controls
        left_panel = ttk.LabelFrame(main_container, text="Input Parameters", padding="10")
        left_panel.grid(row=0, column=0, sticky='nsew', padx=(0, 5))
        
        self.input_panel = InputPanel(left_panel, self._on_calculate)
        self.input_panel.pack(fill='both', expand=True)
        
        # Right panel - Split into visualization and results
        right_panel = ttk.Frame(main_container)
        right_panel.grid(row=0, column=1, sticky='nsew')
        right_panel.columnconfigure(0, weight=1)
        right_panel.rowconfigure(0, weight=3)
        right_panel.rowconfigure(1, weight=2)
        
        # Visualization panel (top right)
        viz_frame = ttk.LabelFrame(right_panel, text="Visualization", padding="5")
        viz_frame.grid(row=0, column=0, sticky='nsew', pady=(0, 5))
        
        self.viz_panel = VisualizationPanel(viz_frame)
        self.viz_panel.pack(fill='both', expand=True)
        
        # Results panel (bottom right)
        results_frame = ttk.LabelFrame(right_panel, text="Results & Iterations", padding="5")
        results_frame.grid(row=1, column=0, sticky='nsew')
        
        self.results_panel = ResultsPanel(results_frame)
        self.results_panel.pack(fill='both', expand=True)
    
    def _create_status_bar(self):
        """Create status bar at bottom"""
        status_frame = ttk.Frame(self.root)
        status_frame.grid(row=1, column=0, sticky='ew')
        
        self.status_var = tk.StringVar(value="Ready")
        status_label = ttk.Label(status_frame, textvariable=self.status_var, 
                                relief=tk.SUNKEN, anchor='w')
        status_label.pack(side='left', fill='x', expand=True, padx=2, pady=2)
        
        # Add progress bar
        self.progress = ttk.Progressbar(status_frame, mode='indeterminate', length=100)
        self.progress.pack(side='right', padx=5, pady=2)
    
    def _setup_shortcuts(self):
        """Setup keyboard shortcuts"""
        self.root.bind('<Control-n>', lambda e: self._new_analysis())
        self.root.bind('<Control-e>', lambda e: self._export_csv())
        self.root.bind('<Control-l>', lambda e: self._clear_all())
        self.root.bind('<Control-q>', lambda e: self.root.quit())
        self.root.bind('<F1>', lambda e: self._show_help())
        self.root.bind('<F5>', lambda e: self._on_calculate())
    
    def _center_window(self):
        """Center window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def _on_calculate(self):
        """Handle calculation button click"""
        try:
            # Show progress
            self.progress.start()
            self.status_var.set("Calculating...")
            self.root.update()
            
            # Get input parameters
            params = self.input_panel.get_parameters()
            
            # Validate inputs
            if not self.validator.validate_parameters(params):
                raise ValueError("Invalid input parameters")
            
            # Parse function
            f = self.function_parser.parse(params['function'])
            
            # Run selected method(s)
            results = []
            methods = params['methods'] if params['method'] == 'All' else [params['method']]
            
            for method_name in methods:
                method = self.method_factory.create_method(method_name)
                result = method.solve(f, params)
                results.append((method_name, result))
            
            # Update visualization
            self.viz_panel.plot_results(f, results, params)
            
            # Update results table
            self.results_panel.display_results(results)
            
            # Update status
            self.status_var.set(f"✓ Analysis complete - {len(results)} method(s) executed")
            
        except Exception as e:
            messagebox.showerror("Error", f"Calculation failed:\n{str(e)}")
            self.status_var.set("✗ Error occurred")
        
        finally:
            self.progress.stop()
    
    def _new_analysis(self):
        """Start new analysis"""
        if messagebox.askyesno("New Analysis", "Clear current data and start new analysis?"):
            self._clear_all()
            self.status_var.set("New analysis started")
    
    def _clear_all(self):
        """Clear all data and plots"""
        self.input_panel.reset()
        self.viz_panel.clear()
        self.results_panel.clear()
        self.status_var.set("All data cleared")
    
    def _export_csv(self):
        """Export results to CSV"""
        try:
            self.results_panel.export_to_csv()
            self.status_var.set("✓ Results exported successfully")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export:\n{str(e)}")
    
    def _export_plot(self):
        """Export plot to image file"""
        try:
            self.viz_panel.export_plot()
            self.status_var.set("✓ Plot exported successfully")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export plot:\n{str(e)}")
    
    def _show_settings(self):
        """Show settings dialog"""
        messagebox.showinfo("Settings", "Settings dialog - To be implemented")
    
    def _toggle_grid(self):
        """Toggle grid visibility"""
        self.viz_panel.toggle_grid()
    
    def _toggle_dark_mode(self):
        """Toggle dark mode"""
        messagebox.showinfo("Dark Mode", "Dark mode - To be implemented")
    
    def _compare_methods(self):
        """Open method comparison tool"""
        messagebox.showinfo("Compare Methods", "Method comparison - To be implemented")
    
    def _function_calculator(self):
        """Open function calculator"""
        messagebox.showinfo("Calculator", "Function calculator - To be implemented")
    
    def _open_example(self):
        """Load example function"""
        examples = [
            "x**3 - 4*x - 9",
            "np.exp(-x) - x",
            "x*np.sin(x) - 1",
            "x**2 - 2"
        ]
        # Simple example selection - could be enhanced
        self.input_panel.set_function(examples[0])
    
    def _show_help(self):
        """Show user guide"""
        help_text = """Root-Finding Visualizer - Quick Guide
        
Methods:
• Bisection: Bracketing method, guaranteed convergence
• False Position: Similar to bisection, faster convergence
• Newton-Raphson: Uses derivatives, quadratic convergence
• Fixed Point: Converts f(x)=0 to x=g(x)

Keyboard Shortcuts:
• Ctrl+N: New analysis
• Ctrl+E: Export results
• Ctrl+L: Clear all
• F5: Run calculation
• F1: Show this help

Tips:
- Use numpy functions: np.sin(), np.exp(), np.log()
- For bracketing methods (Bisection, False Position), ensure f(a) and f(b) have opposite signs
- For Newton-Raphson, choose x0 close to the root
- For Fixed Point, ensure |g'(x)| < 1 near the root"""
        
        messagebox.showinfo("User Guide", help_text)
    
    def _about_methods(self):
        """Show information about methods"""
        info = """Root-Finding Methods Overview
        
BISECTION METHOD
• Bracketing method
• Requires: f(a)·f(b) < 0
• Convergence: Linear, guaranteed
• Best for: Reliable root finding

FALSE POSITION (Regula Falsi)
• Modified bisection
• Uses linear interpolation
• Convergence: Superlinear
• Best for: Faster than bisection

NEWTON-RAPHSON
• Uses first derivative
• Formula: x(n+1) = x(n) - f(x)/f'(x)
• Convergence: Quadratic
• Best for: Fast convergence when near root

FIXED POINT ITERATION
• Solves x = g(x)
• Requires: |g'(x)| < 1
• Convergence: Depends on g(x)
• Best for: Special problem structures"""
        
        messagebox.showinfo("About Methods", info)
    
    def _show_about(self):
        """Show about dialog"""
        about_text = """Root-Finding Visualizer & Solver
Professional Edition v2.0

Team Project - Numerical Analysis
Members:
• Member 1: Core Methods
• Member 2: GUI Development
• Member 3: Utilities
• Member 4: Data Models

© 2024 - Educational Project"""
        
        messagebox.showinfo("About", about_text)


if __name__ == '__main__':
    root = tk.Tk()
    app = RootFinderGUI(root)
    root.mainloop()