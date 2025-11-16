"""
Results Panel Component
Displays iteration table and summary
"""

import tkinter as tk
from tkinter import ttk, filedialog
import csv

class ResultsPanel(ttk.Frame):
    """Panel for displaying results table"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.results_data = []
        self.create_widgets()
    
    def create_widgets(self):
        """Create results table"""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill='both', expand=True)
        
        # Iterations tab
        iter_frame = ttk.Frame(self.notebook)
        self.notebook.add(iter_frame, text='Iterations')
        
        # Create treeview with scrollbars
        scroll_y = ttk.Scrollbar(iter_frame, orient='vertical')
        scroll_x = ttk.Scrollbar(iter_frame, orient='horizontal')
        
        columns = ('Method', 'Iter', 'a', 'b', 'c/x', 'f(x)', 'Error')
        self.tree = ttk.Treeview(iter_frame, columns=columns, show='headings',
                                yscrollcommand=scroll_y.set,
                                xscrollcommand=scroll_x.set,
                                height=15)
        
        scroll_y.config(command=self.tree.yview)
        scroll_x.config(command=self.tree.xview)
        
        # Configure columns
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor='center')
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky='nsew')
        scroll_y.grid(row=0, column=1, sticky='ns')
        scroll_x.grid(row=1, column=0, sticky='ew')
        
        iter_frame.columnconfigure(0, weight=1)
        iter_frame.rowconfigure(0, weight=1)
        
        # Summary tab
        summary_frame = ttk.Frame(self.notebook)
        self.notebook.add(summary_frame, text='Summary')
        
        self.summary_text = tk.Text(summary_frame, wrap='word', font=('Consolas', 10))
        self.summary_text.pack(fill='both', expand=True, padx=5, pady=5)
    
    def display_results(self, results):
        """Display results in table"""
        # Clear existing
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        self.results_data = []
        summary_lines = []
        
        for method_name, result in results:
            iterations = result.get('iterations', [])
            root = result.get('root', None)
            
            summary_lines.append(f"\n{'='*60}")
            summary_lines.append(f"METHOD: {method_name}")
            summary_lines.append(f"{'='*60}")
            summary_lines.append(f"Root found: {root:.10f}" if root else "No root found")
            summary_lines.append(f"Iterations: {len(iterations)}")
            
            if iterations:
                final_error = iterations[-1].get('error', 'N/A')
                summary_lines.append(f"Final error: {final_error:.2e}" if isinstance(final_error, float) else f"Final error: {final_error}")
            
            for it in iterations[:100]:  # Limit display
                iter_num = it.get('iter', '')
                a_val = f"{it['a']:.6f}" if 'a' in it else ''
                b_val = f"{it['b']:.6f}" if 'b' in it else ''
                
                cx_val = ''
                if 'c' in it:
                    cx_val = f"{it['c']:.6f}"
                elif 'x' in it:
                    cx_val = f"{it['x']:.6f}"
                
                fx_val = ''
                if 'f(c)' in it:
                    fx_val = f"{it['f(c)']:.6e}"
                elif 'f(x)' in it:
                    fx_val = f"{it['f(x)']:.6e}"
                
                error_val = f"{it['error']:.6e}" if 'error' in it else ''
                
                values = (method_name, iter_num, a_val, b_val, cx_val, fx_val, error_val)
                self.tree.insert('', 'end', values=values)
                self.results_data.append({
                    'Method': method_name,
                    'Iteration': iter_num,
                    'a': a_val,
                    'b': b_val,
                    'c/x': cx_val,
                    'f(x)': fx_val,
                    'Error': error_val
                })
        
        # Update summary
        self.summary_text.delete('1.0', tk.END)
        self.summary_text.insert('1.0', '\n'.join(summary_lines))
    
    def clear(self):
        """Clear results"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.summary_text.delete('1.0', tk.END)
        self.results_data = []
    
    def export_to_csv(self):
        """Export results to CSV file"""
        if not self.results_data:
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension='.csv',
            filetypes=[('CSV files', '*.csv'), ('All files', '*.*')]
        )
        
        if filename:
            with open(filename, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['Method', 'Iteration', 'a', 'b', 'c/x', 'f(x)', 'Error'])
                writer.writeheader()
                writer.writerows(self.results_data)