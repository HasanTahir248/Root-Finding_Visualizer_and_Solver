"""
Results Panel Component
Displays calculation results and iteration tables
Modern, card-based layout using CustomTkinter
"""

import customtkinter as ctk
from src.gui.styles import AppTheme

class ResultsPanel(ctk.CTkFrame):
    """Panel for displaying results and iteration data"""
    
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.results = []
        
        # Main Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        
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
            height=24,
            width=80,
            command=self.export_to_csv,
            state="disabled"
        )
        self.btn_export.pack(side="right")
        
        # Scrollable Content Area (Replaces Treeview)
        self.content_area = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            label_text=""
        )
        self.content_area.grid(row=1, column=0, sticky="nsew")
        self.content_area.grid_columnconfigure(0, weight=1)
        
        # Initial State
        self.clear()
        
    def display_results(self, results):
        """Display list of results"""
        self.results = results
        self.btn_export.configure(state="normal")
        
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
        
        # --- Iteration Table (Collapsible) ---
        # We'll show the first few and last few iterations, or a button to expand
        # For now, let's just show a simple table-like grid for all iterations if < 20, else abbreviated
        
        iterations = result.get('iterations', [])
        if not iterations:
            return

        table_frame = ctk.CTkFrame(card, fg_color="#f1f5f9", corner_radius=5)
        table_frame.pack(fill="x", padx=15, pady=(0, 15))
        
        # Table Header
        headers = ["Iter", "x_new", "Error"]
        # Different methods have different keys (a, b, c vs x, etc)
        # We normalize for display: always show iteration, estimate, error
        
        for i, h in enumerate(headers):
            ctk.CTkLabel(
                table_frame, 
                text=h, 
                font=("Consolas", 11, "bold"),
                text_color=AppTheme.TEXT_SECONDARY
            ).grid(row=0, column=i, sticky="ew", padx=5, pady=5)
        
        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_columnconfigure(1, weight=2)
        table_frame.grid_columnconfigure(2, weight=2)

        # Table Rows
        display_rows = iterations
        MAX_ROWS = 10
        if len(iterations) > MAX_ROWS:
            display_rows = iterations[:5] + [{'iter': '...', 'x': '...', 'error': '...'}] + iterations[-5:]
            
        for i, row_data in enumerate(display_rows):
            # Extract normalized data
            iter_num = row_data.get('iter', i+1)
            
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
            r = i + 1
            ctk.CTkLabel(table_frame, text=str(iter_num), font=("Consolas", 11)).grid(row=r, column=0, pady=2)
            ctk.CTkLabel(table_frame, text=val_str, font=("Consolas", 11)).grid(row=r, column=1, pady=2)
            ctk.CTkLabel(table_frame, text=err_str, font=("Consolas", 11)).grid(row=r, column=2, pady=2)

    def clear(self):
        """Clear results"""
        self.results = []
        self.btn_export.configure(state="disabled")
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
