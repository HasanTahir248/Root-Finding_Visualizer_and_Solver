"""
Visualization Panel Component
Displays plots using matplotlib embedded in CustomTkinter
"""

import customtkinter as ctk
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import numpy as np
from src.gui.styles import AppTheme

class VisualizationPanel(ctk.CTkFrame):
    """Panel for matplotlib plots"""
    
    def __init__(self, parent):
        super().__init__(parent, fg_color="white", corner_radius=AppTheme.CORNER_RADIUS) # Matplotlib looks best on white usually
        self.show_grid = True
        self.current_plot_index = 0  # 0: Function, 1: Convergence
        self.results_cache = None
        self.f_cache = None
        self.params_cache = None
        
        # Grid layout
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create matplotlib canvas and controls"""
        
        # Top Control Bar
        control_frame = ctk.CTkFrame(self, fg_color="transparent")
        control_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=5)
        
        # Navigation Buttons (Left)
        nav_frame = ctk.CTkFrame(control_frame, fg_color="transparent")
        nav_frame.pack(side="left")
        
        ctk.CTkButton(
            nav_frame, 
            text="< Prev", 
            width=60,
            height=24,
            fg_color="transparent",
            text_color=AppTheme.PRIMARY_COLOR,
            hover_color="#f0f0f0",
            command=self.prev_graph
        ).pack(side="left")
        
        self.lbl_graph_title = ctk.CTkLabel(
            nav_frame, 
            text="Function Plot", 
            font=AppTheme.subheader_font(),
            text_color=AppTheme.TEXT_COLOR
        )
        self.lbl_graph_title.pack(side="left", padx=15)
        
        ctk.CTkButton(
            nav_frame, 
            text="Next >", 
            width=60,
            height=24,
            fg_color="transparent",
            text_color=AppTheme.PRIMARY_COLOR,
            hover_color="#f0f0f0",
            command=self.next_graph
        ).pack(side="left")
        
        # Legend Toggle (Right)
        self.legend_visible = True
        self.btn_legend = ctk.CTkButton(
            control_frame, 
            text="Toggle Legend", 
            width=100,
            height=24,
            fg_color="transparent",
            border_width=1,
            border_color=AppTheme.TEXT_SECONDARY,
            text_color=AppTheme.TEXT_SECONDARY,
            hover_color="#f0f0f0",
            command=self.toggle_legend
        )
        self.btn_legend.pack(side="right")

        # Create figure - One plot only
        # Set figure facecolor to match container
        self.figure = Figure(figsize=(10, 6), dpi=100, facecolor='white') 
        self.ax = self.figure.add_subplot(111)
        self.figure.tight_layout(pad=3.0)
        
        # Create canvas
        self.canvas_frame = ctk.CTkFrame(self, fg_color="white") # Wrapper to ensure white bg
        self.canvas_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
        
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.canvas_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Add matplotlib toolbar
        # Note: Toolbar is Tk widget, styling is limited but it works
        toolbar_frame = ctk.CTkFrame(self, height=30, fg_color="transparent")
        toolbar_frame.grid(row=2, column=0, sticky="ew")
        
        # We need to pack the toolbar into a frame that respects CTk layout
        # But toolbar needs a TK master. CTkFrame IS a TK master, so it's fine.
        toolbar = NavigationToolbar2Tk(self.canvas, toolbar_frame)
        toolbar.update()
        # Remove the weird borders toolbar adds sometimes
        toolbar.config(background='white')
        for button in toolbar.winfo_children():
            button.config(background='white')
    
    def plot_results(self, f, results, params):
        """Store data and plot current view"""
        self.f_cache = f
        self.results_cache = results
        self.params_cache = params
        self._update_plot()
        
    def _update_plot(self):
        """Redraw the current plot based on index"""
        self.ax.clear()
        
        if not self.results_cache:
            self.ax.text(0.5, 0.5, 'No data to display', 
                        ha='center', va='center', transform=self.ax.transAxes)
            self.canvas.draw()
            return

        if self.current_plot_index == 0:
            self._plot_function()
            self.lbl_graph_title.configure(text="Function Plot")
        else:
            self._plot_convergence()
            self.lbl_graph_title.configure(text="Convergence Analysis")
            
        self.canvas.draw()

    def _plot_function(self):
        """Plot function and root approximations"""
        f = self.f_cache
        params = self.params_cache
        results = self.results_cache
        
        a, b = params['a'], params['b']
        x_range = b - a
        xs = np.linspace(a - x_range*0.2, b + x_range*0.2, 500)
        
        try:
            ys = f(xs)
            self.ax.plot(xs, ys, 'b-', linewidth=2, label='f(x)')
            self.ax.axhline(0, color='k', linewidth=0.5, linestyle='--')
            
            colors = {'Bisection': 'red', 'False Position': 'green', 
                     'Newton-Raphson': 'purple', 'Fixed Point': 'orange'}
            
            for method_name, result in results:
                iters = result.get('iterations', [])
                if not iters: continue
                
                # Get x values
                if 'c' in iters[0]: xs_pts = [it['c'] for it in iters]
                elif 'x' in iters[0]: xs_pts = [it['x'] for it in iters]
                else: continue
                
                ys_pts = [f(x) for x in xs_pts]
                color = colors.get(method_name, 'gray')
                
                self.ax.scatter(xs_pts, ys_pts, c=color, s=30, alpha=0.6,
                              label=f'{method_name}', zorder=5)
                
                if xs_pts:
                    final_x = xs_pts[-1]
                    self.ax.scatter([final_x], [f(final_x)], c=color, s=100,
                                  marker='*', edgecolors='black', linewidths=1.5,
                                  zorder=10)
            
            self.ax.set_xlabel('x', fontsize=10)
            self.ax.set_ylabel('f(x)', fontsize=10)
            self.ax.set_title('Function Behavior & Root Locations', fontsize=12, fontweight='bold')
            self.ax.grid(self.show_grid, alpha=0.3)
            
            if self.legend_visible:
                self.ax.legend(loc='best', fontsize=9)
                
        except Exception as e:
            self.ax.text(0.5, 0.5, f'Error: {str(e)}', ha='center', va='center')

    def _plot_convergence(self):
        """Plot error convergence"""
        results = self.results_cache
        colors = {'Bisection': 'red', 'False Position': 'green', 
                 'Newton-Raphson': 'purple', 'Fixed Point': 'orange'}
        
        has_data = False
        for method_name, result in results:
            iters = result.get('iterations', [])
            errors = [it.get('error', 0) for it in iters]
            if errors and len(errors) > 0:
                has_data = True
                iterations = list(range(1, len(errors) + 1))
                color = colors.get(method_name, 'gray')
                self.ax.semilogy(iterations, errors, 'o-', color=color,
                               label=method_name, linewidth=2, markersize=4)
        
        self.ax.set_xlabel('Iteration', fontsize=10)
        self.ax.set_ylabel('Error (log scale)', fontsize=10)
        self.ax.set_title('Convergence Speed Analysis', fontsize=12, fontweight='bold')
        self.ax.grid(self.show_grid, alpha=0.3)
        
        if self.legend_visible and has_data:
            self.ax.legend(loc='best', fontsize=9)
        elif not has_data:
             self.ax.text(0.5, 0.5, 'No convergence data', ha='center', va='center')

    def next_graph(self):
        self.current_plot_index = (self.current_plot_index + 1) % 2
        self._update_plot()
        
    def prev_graph(self):
        self.current_plot_index = (self.current_plot_index - 1) % 2
        self._update_plot()
        
    def toggle_legend(self):
        self.legend_visible = not self.legend_visible
        self._update_plot()

    def clear(self):
        """Clear all plots"""
        self.results_cache = None
        self.f_cache = None
        self.params_cache = None
        self.ax.clear()
        self.ax.text(0.5, 0.5, 'No data to display', 
                    ha='center', va='center', transform=self.ax.transAxes)
        self.canvas.draw()
    
    def toggle_grid(self):
        """Toggle grid visibility"""
        self.show_grid = not self.show_grid
        self._update_plot()
    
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
