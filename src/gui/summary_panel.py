"""
Summary Panel Component
Displays AI-generated summaries of results
"""

import customtkinter as ctk
from src.gui.styles import AppTheme
import threading

class SummaryPanel(ctk.CTkFrame):
    """Panel for displaying AI-generated summaries"""
    
    def __init__(self, parent, gemini_client):
        super().__init__(parent, fg_color=AppTheme.CARD_BG_COLOR, corner_radius=AppTheme.CORNER_RADIUS)
        self.gemini_client = gemini_client
        
        # Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=15, pady=(10, 5))
        
        ctk.CTkLabel(
            header, 
            text="AI Analysis Summary", 
            font=AppTheme.subheader_font(),
            text_color=AppTheme.PRIMARY_COLOR
        ).pack(side="left")
        
        # Content Area
        self.summary_text = ctk.CTkTextbox(
            self,
            font=AppTheme.body_font(),
            text_color=AppTheme.TEXT_COLOR,
            fg_color="transparent",
            wrap="word",
            height=150
        )
        self.summary_text.grid(row=1, column=0, sticky="nsew", padx=15, pady=(0, 15))
        self.summary_text.insert("0.0", "Run a calculation to see the AI summary...")
        self.summary_text.configure(state="disabled")

    def update_summary(self, results, params):
        """Update the summary text using Gemini API in a background thread"""
        self.summary_text.configure(state="normal")
        self.summary_text.delete("0.0", "end")
        self.summary_text.insert("0.0", "Generating summary...")
        self.summary_text.configure(state="disabled")
        
        # Run API call in a separate thread to avoid freezing the GUI
        thread = threading.Thread(target=self._generate_and_display, args=(results, params))
        thread.daemon = True
        thread.start()

    def _generate_and_display(self, results, params):
        summary = self.gemini_client.generate_summary(results, params)
        
        # Update UI in the main thread
        self.after(0, lambda: self._display_summary(summary))

    def _display_summary(self, summary):
        self.summary_text.configure(state="normal")
        self.summary_text.delete("0.0", "end")
        self.summary_text.insert("0.0", summary)
        self.summary_text.configure(state="disabled")

    def clear(self):
        self.summary_text.configure(state="normal")
        self.summary_text.delete("0.0", "end")
        self.summary_text.insert("0.0", "Run a calculation to see the AI summary...")
        self.summary_text.configure(state="disabled")
