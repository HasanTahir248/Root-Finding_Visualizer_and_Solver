"""
Visualization Panel Component
Displays plots using matplotlib
"""

import tkinter as tk
from tkinter import ttk
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import numpy as np

class VisualizationPanel(ttk.Frame):
    """Panel for matplotlib plots"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.create_widgets()
        self.show_grid = True
    
    def create_widgets(self):
        """Create matplotlib canvas"""
        # Create figure with subplots
        self.figure = Figure(figsize=(10, 6), dpi=100)
        self.ax_func = self.figure.add_subplot(211)
        self.ax_error = self.figure.add_subplot(212)
        
        self.figure.tight_layout(pad=3.0)
        
        # Create canvas
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Add toolbar
        toolbar = NavigationToolbar2Tk(self.canvas, self)
        toolbar.update()
        toolbar.pack(side='bottom', fill='x')
    
    def plot_results(self, f, results, params):
        """Plot function and convergence"""
        self.ax_func.clear()
        self.ax_error.clear()
        
        # Plot function
        a, b = params['a'], params['b']
        x_range = b - a
        xs = np.linspace(a - x_range*0.2, b + x_range*0.2, 500)
        
        try:
            ys = f(xs)
            self.ax_func.plot(xs, ys, 'b-', linewidth=2, label='f(x)')
            self.ax_func.axhline(0, color='k', linewidth=0.5, linestyle='--')
            self.ax_func.grid(self.show_grid, alpha=0.3)
            self.ax_func.set_xlabel('x', fontsize=10)
            self.ax_func.set_ylabel('f(x)', fontsize=10)
            self.ax_func.set_title('Function Plot with Root Approximations', 
                                  fontsize=12, fontweight='bold')
            
            colors = {'Bisection': 'red', 'False Position': 'green', 
                     'Newton-Raphson': 'purple', 'Fixed Point': 'orange'}
            
            # Plot iterations for each method
            for method_name, result in results:
                iters = result.get('iterations', [])
                if not iters:
                    continue
                
                # Get x values
                if 'c' in iters[0]:
                    xs_pts = [it['c'] for it in iters]
                elif 'x' in iters[0]:
                    xs_pts = [it['x'] for it in iters]
                else:
                    continue
                
                ys_pts = [f(x) for x in xs_pts]
                color = colors.get(method_name, 'gray')
                
                # Plot iteration points
                self.ax_func.scatter(xs_pts, ys_pts, c=color, s=30, alpha=0.6,
                                   label=f'{method_name} ({len(iters)} iter)', zorder=5)
                
                # Mark final root
                if xs_pts:
                    final_x = xs_pts[-1]
                    self.ax_func.scatter([final_x], [f(final_x)], c=color, s=100,
                                       marker='*', edgecolors='black', linewidths=1.5,
                                       zorder=10)
                
                # Plot error convergence
                errors = [it.get('error', 0) for it in iters]
                if errors:
                    iterations = list(range(1, len(errors) + 1))
                    self.ax_error.semilogy(iterations, errors, 'o-', color=color,
                                          label=method_name, linewidth=2, markersize=4)
            
            self.ax_func.legend(loc='best', fontsize=9)
            
            # Error plot styling
            self.ax_error.grid(self.show_grid, alpha=0.3)
            self.ax_error.set_xlabel('Iteration', fontsize=10)
            self.ax_error.set_ylabel('Error (log scale)', fontsize=10)
            self.ax_error.set_title('Convergence Analysis', fontsize=12, fontweight='bold')
            self.ax_error.legend(loc='best', fontsize=9)
            
            self.figure.tight_layout()
            self.canvas.draw()
            
        except Exception as e:
            print(f"Plotting error: {e}")
    
    def clear(self):
        """Clear all plots"""
        self.ax_func.clear()
        self.ax_error.clear()
        self.ax_func.text(0.5, 0.5, 'No data to display', 
                         ha='center', va='center', transform=self.ax_func.transAxes)
        self.ax_error.text(0.5, 0.5, 'No data to display',
                          ha='center', va='center', transform=self.ax_error.transAxes)
        self.canvas.draw()
    
    def toggle_grid(self):
        """Toggle grid visibility"""
        self.show_grid = not self.show_grid
        self.ax_func.grid(self.show_grid, alpha=0.3)
        self.ax_error.grid(self.show_grid, alpha=0.3)
        self.canvas.draw()
    
    def export_plot(self):
        """Export plot to file"""
        from tkinter import filedialog
        filename = filedialog.asksaveasfilename(
            defaultextension='.png',
            filetypes=[('PNG files', '*.png'), ('PDF files', '*.pdf'), 
                      ('SVG files', '*.svg'), ('All files', '*.*')]
        )
        if filename:
            self.figure.savefig(filename, dpi=300, bbox_inches='tight')