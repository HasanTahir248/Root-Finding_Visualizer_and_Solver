"""
Main GUI Window - Root-Finding Visualizer
Modern, professional interface with enhanced user experience using CustomTkinter
"""

import customtkinter as ctk
from tkinter import messagebox
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.gui.input_panel import InputPanel
from src.gui.visualization_panel import VisualizationPanel
from src.gui.results_panel import ResultsPanel
from src.gui.styles import AppTheme
from src.core.method_factory import MethodFactory
from src.utils.function_parser import FunctionParser
from src.utils.validators import InputValidator
from src.models.settings import AppSettings


class RootFinderGUI(ctk.CTk):
    """Main application window with modern CustomTkinter interface"""
    
    def __init__(self):
        super().__init__()
        
        # Initialize Settings & Theme
        AppTheme.apply_theme()
        
        # Window Setup
        self.title("Root-Finding Visualizer & Solver - Professional Edition")
        self.geometry("1400x900")
        self.configure(fg_color=AppTheme.BG_COLOR)
        
        # Core Components
        self.settings = AppSettings()
        self.method_factory = MethodFactory()
        self.function_parser = FunctionParser()
        self.validator = InputValidator()
        
        # Create Layout
        self._create_layout()
        
        # Bind keyboard shortcuts
        self._setup_shortcuts()
        
        # Center window
        self._center_window()
    
    def _create_layout(self):
        """Create main application layout"""
        # Configure grid
        self.grid_columnconfigure(1, weight=3) # Visualization side bigger
        self.grid_rowconfigure(0, weight=1)
        
        # --- LEFT SIDE: INPUT ---
        # We don't need a container frame, InputPanel can be the widget itself
        self.input_panel = InputPanel(self, self._on_calculate)
        self.input_panel.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)
        
        # --- RIGHT SIDE: VIZ & RESULTS ---
        self.right_container = ctk.CTkFrame(self, fg_color="transparent")
        self.right_container.grid(row=0, column=1, sticky="nsew", padx=(0, 15), pady=15)
        self.right_container.grid_columnconfigure(0, weight=1)
        self.right_container.grid_rowconfigure(0, weight=3) # Viz gets more space
        self.right_container.grid_rowconfigure(2, weight=2) # Results gets less
        
        # 1. Visualization Panel
        self.viz_panel = VisualizationPanel(self.right_container)
        self.viz_panel.grid(row=0, column=0, sticky="nsew")
        
        # 2. Toggle Results Button
        self.results_visible = True
        self.btn_toggle_results = ctk.CTkButton(
            self.right_container, 
            text="▼ Hide Results Console",
            font=AppTheme.small_font(),
            fg_color="transparent",
            text_color=AppTheme.PRIMARY_COLOR,
            hover_color=AppTheme.BG_COLOR, # subtle hover
            height=24,
            command=self._toggle_results,
            anchor="w"
        )
        self.btn_toggle_results.grid(row=1, column=0, sticky="ew", pady=(5, 5))
        
        # 3. Results Panel
        self.results_panel = ResultsPanel(self.right_container)
        self.results_panel.grid(row=2, column=0, sticky="nsew")

    def _toggle_results(self):
        """Toggle results panel visibility with animation simulation"""
        if self.results_visible:
            self.results_panel.grid_remove()
            self.btn_toggle_results.configure(text="▲ Show Results Console")
            # Adjust weights to give viz full height
            self.right_container.grid_rowconfigure(2, weight=0)
            self.results_visible = False
        else:
            self.results_panel.grid(row=2, column=0, sticky="nsew")
            self.btn_toggle_results.configure(text="▼ Hide Results Console")
            self.right_container.grid_rowconfigure(2, weight=2)
            self.results_visible = True
    
    def _setup_shortcuts(self):
        """Setup keyboard shortcuts"""
        self.bind('<Control-n>', lambda e: self._new_analysis())
        self.bind('<Control-e>', lambda e: self._export_csv())
        self.bind('<Control-l>', lambda e: self._clear_all())
        self.bind('<Control-q>', lambda e: self.quit())
        # self.bind('<F1>', lambda e: self._show_help()) # Messageboxes need update
        self.bind('<F5>', lambda e: self._on_calculate())

    def _center_window(self):
        """Center window on screen"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')

    def _on_calculate(self):
        """Handle calculation button click"""
        try:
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
            
            # Auto-open results if they were hidden
            if not self.results_visible:
                self._toggle_results()
            
        except Exception as e:
            # We need to use standard messagebox or a CTk dialog
            # Standard messagebox usually works fine with CTk
            messagebox.showerror("Error", f"Calculation failed:\n{str(e)}")
    
    def _new_analysis(self):
        if messagebox.askyesno("New Analysis", "Clear current data and start new analysis?"):
            self._clear_all()

    def _clear_all(self):
        self.input_panel.reset()
        self.viz_panel.clear()
        self.results_panel.clear()

    def _export_csv(self):
        try:
            self.results_panel.export_to_csv()
            messagebox.showinfo("Success", "Results exported successfully")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export:\n{str(e)}")


if __name__ == '__main__':
    app = RootFinderGUI()
    app.mainloop()
