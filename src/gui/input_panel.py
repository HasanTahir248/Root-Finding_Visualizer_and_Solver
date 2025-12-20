"""
Input Panel Component
Handles user input for function and parameters
Redesigned with CustomTkinter for a modern look
"""

import customtkinter as ctk
from src.gui.styles import AppTheme

class InputPanel(ctk.CTkFrame):
    """Panel for entering function and method parameters"""
    
    def __init__(self, parent, calculate_callback):
        super().__init__(parent, fg_color=AppTheme.CARD_BG_COLOR, corner_radius=AppTheme.CORNER_RADIUS)
        self.calculate_callback = calculate_callback
        # Give the panel more breathing room so buttons don't get clipped
        self.configure(width=540)
        
        # State for examples cycling
        self.example_indices = {
            'Polynomial': 0,
            'Transcendental': 0,
            'Trigonometric': 0
        }
        
        self.example_data = {
            'Polynomial': [
                {'func': 'x**3 - 4*x - 9', 'a': 2, 'b': 3, 'x0': 2.5},
                {'func': 'x**2 - 2', 'a': 1, 'b': 2, 'x0': 1.5},
                {'func': 'x**4 - x - 10', 'a': 1, 'b': 2, 'x0': 1.8},
                {'func': '2*x**3 - 11.7*x**2 + 17.7*x - 5', 'a': 0, 'b': 1, 'x0': 0.5}
            ],
            'Transcendental': [
                {'func': 'np.exp(-x) - x', 'a': 0, 'b': 1, 'x0': 0.5},
                {'func': 'x * np.log10(x) - 1.2', 'a': 2, 'b': 3, 'x0': 2.5},
                {'func': 'np.exp(x) - 3*x**2', 'a': 3, 'b': 4, 'x0': 3.5},
                {'func': '2 - x - np.log(x)', 'a': 1, 'b': 2, 'x0': 1.5}
            ],
            'Trigonometric': [
                {'func': 'x*np.sin(x) - 1', 'a': 0, 'b': 2, 'x0': 1.0},
                {'func': 'np.cos(x) - x', 'a': 0, 'b': 1, 'x0': 0.7},
                {'func': 'np.sin(x) - x**2', 'a': 0.5, 'b': 1, 'x0': 0.8},
                {'func': 'x - np.tan(x)', 'a': 4, 'b': 4.7, 'x0': 4.5} 
            ]
        }
        
        # Main Layout: Title + Scrollable Content
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1, minsize=520)
        
        # Title
        self.lbl_title = ctk.CTkLabel(
            self, 
            text="Problem Setup", 
            font=AppTheme.header_font(),
            text_color=AppTheme.PRIMARY_COLOR
        )
        self.lbl_title.grid(row=0, column=0, sticky="w", padx=20, pady=(20, 10))
        
        # Scrollable Container wali cheez
        self.scroll_frame = ctk.CTkScrollableFrame(
            self, 
            fg_color="transparent",
            label_text="" # No internal label
        )
        self.scroll_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 20))
        self.scroll_frame.grid_columnconfigure(0, weight=1)
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create input controls organized in cards"""
        # Section 1: Function
        self._create_section_label("1. Define Function")
        
        # Container for Function Inputs
        self.func_container = ctk.CTkFrame(self.scroll_frame, fg_color="transparent")
        self.func_container.pack(fill="x")
        
        self.func_entry = self._create_input_field(self.func_container, "Function f(x):", "x**3 - 4*x - 9", "Enter python expression")
        
        # Fixed point g(x) - initially hidden hame nhi chahiye
        self.g_frame = ctk.CTkFrame(self.func_container, fg_color="transparent")
        # Grid it below func entry inside container
        
        lbl_g = ctk.CTkLabel(self.g_frame, text="Fixed-point g(x):", font=AppTheme.body_font(), text_color=AppTheme.TEXT_COLOR)
        lbl_g.pack(anchor="w", pady=(5, 2))
        
        lbl_info = ctk.CTkLabel(self.g_frame, text="Required for Fixed Point method", font=AppTheme.small_font(), text_color=AppTheme.TEXT_SECONDARY)
        lbl_info.pack(anchor="w", pady=(0, 5))
        
        self.g_entry = ctk.CTkEntry(
            self.g_frame, 
            placeholder_text="e.g. (x**3 - 9)/4",
            font=AppTheme.body_font(),
            height=35
        )
        self.g_entry.pack(fill="x")
        self.g_entry.insert(0, "(x**3 - 9)/4")

        # Section 2: Method
        # Header Container
        method_header_frame = ctk.CTkFrame(self.scroll_frame, fg_color="transparent")
        method_header_frame.pack(fill="x", padx=10, pady=(10, 5))
        
        # Label
        lbl = ctk.CTkLabel(method_header_frame, text="2. Choose Method", font=AppTheme.subheader_font(), text_color=AppTheme.TEXT_COLOR)
        lbl.pack(side="left")
        
        # Select All Button (Top Right of Method Section)
        self.btn_select_all = ctk.CTkButton(
            method_header_frame,
            text="Select All (Compare)",
            fg_color="transparent",
            text_color=AppTheme.PRIMARY_COLOR,
            font=AppTheme.small_font(),
            height=20,
            command=lambda: self._select_method('All')
        )
        self.btn_select_all.pack(side="right")
        
        # Method Grid Container
        method_grid = ctk.CTkFrame(self.scroll_frame, fg_color="transparent")
        method_grid.pack(fill="x", pady=(0, 20), padx=10)
        method_grid.grid_columnconfigure(0, weight=1)
        method_grid.grid_columnconfigure(1, weight=1)
        
        self.method_var = ctk.StringVar(value="All")
        self.method_buttons = {}
        
        methods = [
            ('Bisection Method', 'Bisection'),
            ('False Position', 'False Position'),
            ('Newton-Raphson', 'Newton-Raphson'),
            ('Fixed Point', 'Fixed Point')
        ]
        
        for i, (text, value) in enumerate(methods):
            btn = ctk.CTkButton(
                method_grid,
                text=text,
                font=AppTheme.body_font(),
                fg_color="transparent",
                border_width=2,
                border_color=AppTheme.PRIMARY_COLOR,
                text_color=AppTheme.TEXT_COLOR,
                hover_color=AppTheme.PRIMARY_COLOR, 
                command=lambda v=value: self._select_method(v),
                height=50
            )
            btn.grid(row=i//2, column=i%2, sticky="ew", padx=5, pady=5)
            self.method_buttons[value] = btn

        # Section 3: Configuration
        self._create_section_label("3. Configuration")
        
        # Grid for params
        params_frame = ctk.CTkFrame(self.scroll_frame, fg_color="transparent")
        params_frame.pack(fill="x", padx=10, pady=(0, 20))
        params_frame.grid_columnconfigure(1, weight=1)
        
        # Interval
        ctk.CTkLabel(params_frame, text="Interval [a, b]:", text_color=AppTheme.TEXT_COLOR).grid(row=0, column=0, sticky="w", pady=5)
        interval_box = ctk.CTkFrame(params_frame, fg_color="transparent")
        interval_box.grid(row=0, column=1, sticky="ew", pady=5)
        
        self.a_entry = ctk.CTkEntry(interval_box, width=80)
        self.a_entry.pack(side="left", padx=(0, 5))
        self.a_entry.insert(0, "2")
        
        ctk.CTkLabel(interval_box, text="to", text_color=AppTheme.TEXT_COLOR).pack(side="left", padx=5)
        
        self.b_entry = ctk.CTkEntry(interval_box, width=80)
        self.b_entry.pack(side="left")
        self.b_entry.insert(0, "3")
        
        # Other params
        self.x0_entry = self._add_param_row(params_frame, 1, "Initial Guess (x₀):", "2.5")
        self.tol_entry = self._add_param_row(params_frame, 2, "Tolerance:", "1e-6")
        self.max_iter_entry = self._add_param_row(params_frame, 3, "Max Iterations:", "50")

        # Buttons
        ctk.CTkButton(
            self.scroll_frame, 
            text="Calculate Root", 
            fg_color=AppTheme.PRIMARY_COLOR,
            hover_color=AppTheme.PRIMARY_HOVER,
            height=45,
            font=AppTheme.subheader_font(),
            command=self.calculate_callback
        ).pack(fill="x", padx=20, pady=(10, 10))
        
        ctk.CTkButton(
            self.scroll_frame, 
            text="Reset to Defaults", 
            fg_color="transparent",
            border_width=1,
            border_color=AppTheme.PRIMARY_COLOR,
            text_color=AppTheme.PRIMARY_COLOR,
            hover_color=AppTheme.BG_COLOR,
            command=self.reset
        ).pack(fill="x", padx=20, pady=(0, 20))

        # Quick Examples
        self._create_section_label("Quick Examples")
        
        # Make examples vertically scrollable to avoid horizontal squeezing
        example_box = ctk.CTkScrollableFrame(
            self.scroll_frame,
            fg_color="transparent",
            height=150
        )
        example_box.pack(fill="x", padx=10, pady=(0, 10))
        example_box.grid_columnconfigure(0, weight=1)
        
        categories = ["Polynomial", "Transcendental", "Trigonometric"]
        for i, cat in enumerate(categories):
            ctk.CTkButton(
                example_box,
                text=cat,
                fg_color=AppTheme.BG_COLOR,
                text_color=AppTheme.TEXT_COLOR,
                hover_color="#e0e0e0",
                command=lambda c=cat: self.load_next_example(c)
            ).grid(row=i, column=0, sticky="ew", padx=2, pady=4)

        # Initialize
        self._select_method("All")

    def _create_section_label(self, text):
        lbl = ctk.CTkLabel(self.scroll_frame, text=text, font=AppTheme.subheader_font(), text_color=AppTheme.TEXT_COLOR)
        lbl.pack(anchor="w", padx=10, pady=(10, 5))

    def _create_input_field(self, parent, label, default, placeholder):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", padx=10, pady=(0, 15))
        
        ctk.CTkLabel(frame, text=label, font=AppTheme.body_font(), text_color=AppTheme.TEXT_COLOR).pack(anchor="w", pady=(0, 2))
        entry = ctk.CTkEntry(frame, placeholder_text=placeholder, height=35)
        entry.pack(fill="x")
        entry.insert(0, default)
        return entry

    def _add_param_row(self, parent, row, label, default):
        ctk.CTkLabel(parent, text=label, text_color=AppTheme.TEXT_COLOR).grid(row=row, column=0, sticky="w", pady=5)
        entry = ctk.CTkEntry(parent)
        entry.grid(row=row, column=1, sticky="ew", pady=5)
        entry.insert(0, default)
        return entry

    def _select_method(self, method_value):
        self.method_var.set(method_value)
        
        # Update UI state
        for value, btn in self.method_buttons.items():
            if value == method_value or method_value == 'All':
                btn.configure(fg_color=AppTheme.PRIMARY_COLOR, text_color="white")
            else:
                btn.configure(fg_color="transparent", text_color=AppTheme.TEXT_COLOR)
        
        if method_value == 'All':
            self.btn_select_all.configure(text="Select All (Active)", state="disabled")
        else:
            self.btn_select_all.configure(text="Select All (Compare)", state="normal")
            
        # Toggle G(x) visibility
        if method_value in ['Fixed Point', 'All']:
            self.g_frame.pack(fill="x", padx=10, pady=(0, 15))
        else:
            self.g_frame.pack_forget()

    def get_parameters(self):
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
    
    def reset(self):
        self.func_entry.delete(0, 'end'); self.func_entry.insert(0, 'x**3 - 4*x - 9')
        self._select_method('All')
        self.a_entry.delete(0, 'end'); self.a_entry.insert(0, '2')
        self.b_entry.delete(0, 'end'); self.b_entry.insert(0, '3')
        self.x0_entry.delete(0, 'end'); self.x0_entry.insert(0, '2.5')
        self.tol_entry.delete(0, 'end'); self.tol_entry.insert(0, '1e-6')
        self.max_iter_entry.delete(0, 'end'); self.max_iter_entry.insert(0, '50')
        self.g_entry.delete(0, 'end'); self.g_entry.insert(0, '(x**3 - 9)/4')

    def load_next_example(self, category):
        idx = self.example_indices[category]
        data = self.example_data[category][idx]
        
        self.func_entry.delete(0, 'end'); self.func_entry.insert(0, data['func'])
        self.a_entry.delete(0, 'end'); self.a_entry.insert(0, str(data['a']))
        self.b_entry.delete(0, 'end'); self.b_entry.insert(0, str(data['b']))
        self.x0_entry.delete(0, 'end'); self.x0_entry.insert(0, str(data['x0']))
        
        self.example_indices[category] = (idx + 1) % len(self.example_data[category])
