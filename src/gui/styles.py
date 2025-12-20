"""
Application Styling Constants - CustomTkinter Configuration
Modern color scheme and widget styles - Khan Academy Inspired
"""

import customtkinter as ctk

class AppTheme:
    """Centralized styling configuration for CustomTkinter"""
    
    PRIMARY_COLOR = "#1865f2"       # KA Blue
    PRIMARY_HOVER = "#1453c8"       # Darker Blue
    
    BG_COLOR = "#f7f8fa"            # Light gray background (Window)
    CARD_BG_COLOR = "#ffffff"       # White (Cards/Content)
    
    TEXT_COLOR = "#21242c"          # Dark gray/black
    TEXT_SECONDARY = "#5e6e82"      # Lighter gray
    
    SUCCESS_COLOR = "#00a60e"       # Green
    ERROR_COLOR = "#d92916"         # Red
    
    # Dimensions & Spacing
    CORNER_RADIUS = 10
    BUTTON_CORNER_RADIUS = 8
    
    # Fonts
    FONT_FAMILY = "Helvetica"  
    
    @classmethod
    def apply_theme(cls):
        """Configure global CustomTkinter settings"""
        ctk.set_appearance_mode("Light")  
        ctk.set_default_color_theme("blue") 
        

    @classmethod
    def header_font(cls):
        return (cls.FONT_FAMILY, 20, "bold")
        
    @classmethod
    def subheader_font(cls):
        return (cls.FONT_FAMILY, 16, "bold")
        
    @classmethod
    def body_font(cls):
        return (cls.FONT_FAMILY, 13)
        
    @classmethod
    def small_font(cls):
        return (cls.FONT_FAMILY, 11)
