"""
Results Panel Component
Displays calculation results and iteration tables
Modern, card-based layout using CustomTkinter
"""

import customtkinter as ctk
from src.gui.styles import AppTheme

class ResultsWindow(ctk.CTkToplevel):
    """Window for displaying results and iteration data"""
    
    def __init__(self, parent, results=None):
        super().__init__(parent)
        self.title("Calculation Results & Iterations")
        self.geometry("800x700")
        self.configure(fg_color=AppTheme.BG_COLOR)
        
        self.results = results or []
        
        # Main Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 10))
        
        ctk.CTkLabel(
            header, 
            text="Results & Iterations", 
            font=AppTheme.header_font(),
            text_color=AppTheme.TEXT_COLOR
        ).pack(side="left")
        
        self.btn_export = ctk.CTkButton(
            header,
            text="Export CSV",
            font=AppTheme.small_font(),
            height=30,
            width=100,
            command=self.export_to_csv,
            state="normal" if self.results else "disabled"
        )
        self.btn_export.pack(side="right")

        # Export LaTeX Button
        self.btn_export_latex = ctk.CTkButton(
            header,
            text="Export LaTeX",
            font=AppTheme.small_font(),
            height=30,
            width=100,
            command=self.export_to_latex,
            state="normal" if self.results else "disabled"
        )
        self.btn_export_latex.pack(side="right", padx=(0, 10))
        
        # Scrollable Content Area
        self.content_area = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            label_text=""
        )
        self.content_area.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        self.content_area.grid_columnconfigure(0, weight=1)
        
        # Display results if provided
        if self.results:
            self.display_results(self.results)
        else:
            self.clear()
            
        # Focus and lift - ensure window comes to front
        self.transient(parent)  # Make it stay on top of parent
        self.grab_set()  # Make it modal-like but not blocking
        self.after(50, self.lift)
        self.after(100, self.focus_force)
        self.after(150, lambda: self.attributes('-topmost', True))
        self.after(200, lambda: self.attributes('-topmost', False))

    def export_to_latex(self):
        """Export current results to LaTeX code"""
        from tkinter import filedialog, messagebox
        from src.utils.latex_export import results_to_latex
        if not self.results:
            return
        filename = filedialog.asksaveasfilename(
            defaultextension='.tex',
            filetypes=[('LaTeX files', '*.tex'), ('All files', '*.*')]
        )
        if not filename:
            return
        try:
            # Try to get function expression if available
            function_expr = None
            if hasattr(self.master, 'input_panel'):
                try:
                    function_expr = self.master.input_panel.func_entry.get()
                except Exception:
                    pass
            latex_code = results_to_latex(self.results, function_expr)
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(latex_code)
            messagebox.showinfo("Export Success", "Results exported as LaTeX successfully.")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export LaTeX:\n{str(e)}")
        
    def display_results(self, results):
        """Display list of results"""
        self.results = results
        self.btn_export.configure(state="normal")
        self.btn_export_latex.configure(state="normal")
        
        # Clear previous content
        for widget in self.content_area.winfo_children():
            widget.destroy()
            
        if not results:
            ctk.CTkLabel(self.content_area, text="No results to display", text_color=AppTheme.TEXT_SECONDARY).pack(pady=20)
            return

        for method_name, result in results:
            self._create_result_card(method_name, result)
            
    def _create_result_card(self, method_name, result):
        """Create a card for a single method's result"""
        card = ctk.CTkFrame(self.content_area, fg_color=AppTheme.CARD_BG_COLOR, corner_radius=AppTheme.CORNER_RADIUS)
        card.pack(fill="x", pady=(0, 15), padx=5)
        
        # --- Card Header ---
        header_frame = ctk.CTkFrame(card, fg_color="transparent")
        header_frame.pack(fill="x", padx=15, pady=(10, 5))
        
        # Method Name
        ctk.CTkLabel(
            header_frame, 
            text=method_name, 
            font=AppTheme.subheader_font(),
            text_color=AppTheme.PRIMARY_COLOR
        ).pack(side="left")
        
        # Root Found status
        root_val = result.get('root')
        converged = result.get('converged', False)
        status_color = AppTheme.SUCCESS_COLOR if converged else AppTheme.ERROR_COLOR
        status_text = f"Root: {root_val:.6f}" if root_val is not None else "Failed"
        
        ctk.CTkLabel(
            header_frame,
            text=status_text,
            font=AppTheme.body_font(),
            text_color=status_color
        ).pack(side="right")
        
        # --- Summary Stats ---
        stats_frame = ctk.CTkFrame(card, fg_color="transparent")
        stats_frame.pack(fill="x", padx=15, pady=(0, 10))
        
        iters = result.get('iterations_count', 0)
        final_err = result.get('final_error', 0.0)
        msg = result.get('message', '')
        
        stats_text = f"Iterations: {iters}  |  Final Error: {final_err:.2e}"
        if msg:
            stats_text += f"  |  {msg}"
            
        ctk.CTkLabel(
            stats_frame,
            text=stats_text,
            font=AppTheme.small_font(),
            text_color=AppTheme.TEXT_SECONDARY
        ).pack(anchor="w")
        
        # --- Iteration Table ---
        iterations = result.get('iterations', [])
        if not iterations:
            return

        # Container frame
        table_container = ctk.CTkFrame(card, fg_color="transparent")
        table_container.pack(fill="x", padx=15, pady=(0, 15))
        
        # Determine if scrollable is needed
        if len(iterations) > 10:
            # Use scrollable frame for more than 10 iterations
            table_frame = ctk.CTkScrollableFrame(
                table_container, 
                fg_color="#f1f5f9", 
                corner_radius=5,
                height=250  # Fixed height for scrollable area
            )
            table_frame.pack(fill="x")
        else:
            # Use regular frame for 10 or fewer iterations
            table_frame = ctk.CTkFrame(table_container, fg_color="#f1f5f9", corner_radius=5)
            table_frame.pack(fill="x")
        
        # Table Header
        headers = ["Iter", "x_new", "Error"]
        
        header_frame = ctk.CTkFrame(table_frame, fg_color="transparent")
        header_frame.pack(fill="x", padx=5, pady=5)
        
        for i, h in enumerate(headers):
            col_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
            col_frame.pack(side="left", fill="x", expand=True)
            ctk.CTkLabel(
                col_frame, 
                text=h, 
                font=("Consolas", 11, "bold"),
                text_color=AppTheme.TEXT_SECONDARY,
                anchor="w"
            ).pack(side="left", padx=5)

        # Table Rows - Show all iterations
        for row_data in iterations:
            # Extract normalized data
            iter_num = row_data.get('iter', 0)
            
            # Determine estimate key
            val = row_data.get('x') if 'x' in row_data else row_data.get('c')
            if val is None: val = 0.0
            
            err = row_data.get('error', 0.0)
            
            # Formatting
            if isinstance(val, (float, int)): val_str = f"{val:.6f}"
            else: val_str = str(val)
            
            if isinstance(err, (float, int)): err_str = f"{err:.2e}"
            else: err_str = str(err)
            
            # Draw row
            row_frame = ctk.CTkFrame(table_frame, fg_color="transparent")
            row_frame.pack(fill="x", padx=5, pady=2)
            
            col1 = ctk.CTkFrame(row_frame, fg_color="transparent")
            col1.pack(side="left", fill="x", expand=True)
            ctk.CTkLabel(col1, text=str(iter_num), font=("Consolas", 11), anchor="w").pack(side="left", padx=5)
            
            col2 = ctk.CTkFrame(row_frame, fg_color="transparent")
            col2.pack(side="left", fill="x", expand=True)
            ctk.CTkLabel(col2, text=val_str, font=("Consolas", 11), anchor="w").pack(side="left", padx=5)
            
            col3 = ctk.CTkFrame(row_frame, fg_color="transparent")
            col3.pack(side="left", fill="x", expand=True)
            ctk.CTkLabel(col3, text=err_str, font=("Consolas", 11), anchor="w").pack(side="left", padx=5)

    def clear(self):
        """Clear results"""
        self.results = []
        self.btn_export.configure(state="disabled")
        self.btn_export_latex.configure(state="disabled")
        for widget in self.content_area.winfo_children():
            widget.destroy()
        
        # Placeholder
        ctk.CTkLabel(
            self.content_area, 
            text="Run an analysis to see results", 
            text_color=AppTheme.TEXT_SECONDARY
        ).pack(pady=50)

    def export_to_csv(self):
        """Export current results to CSV"""
        import csv
        from tkinter import filedialog
        
        if not self.results:
            return

        filename = filedialog.asksaveasfilename(
            defaultextension='.csv',
            filetypes=[('CSV files', '*.csv'), ('All files', '*.*')]
        )
        
        if not filename:
            return
            
        try:
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                
                for method_name, result in self.results:
                    writer.writerow([f"Method: {method_name}"])
                    writer.writerow([f"Root: {result.get('root')}", f"Converged: {result.get('converged')}"])
                    writer.writerow([])
                    
                    # Headers
                    iterations = result.get('iterations', [])
                    if iterations:
                        headers = iterations[0].keys()
                        writer.writerow(headers)
                        for it in iterations:
                            writer.writerow(it.values())
                    
                    writer.writerow([])
                    writer.writerow([])
                    
        except Exception as e:
            raise e
