"""
Application Styling Constants
Modern color scheme and widget styles
"""

class AppStyles:
    """Centralized styling configuration"""
    
    # Color scheme - Modern blue/gray
    PRIMARY_COLOR = '#2563eb'      # Blue
    SECONDARY_COLOR = '#64748b'    # Slate gray
    SUCCESS_COLOR = '#10b981'      # Green
    ERROR_COLOR = '#ef4444'        # Red
    WARNING_COLOR = '#f59e0b'      # Amber
    
    BG_COLOR = '#f8fafc'           # Light gray background
    CARD_BG = '#ffffff'            # White
    TEXT_COLOR = '#1e293b'         # Dark gray
    
    # Fonts
    FONT_FAMILY = 'Segoe UI'
    FONT_SIZE_SMALL = 9
    FONT_SIZE_NORMAL = 10
    FONT_SIZE_LARGE = 12
    FONT_SIZE_HEADER = 14
    
    # Spacing
    PADDING_SMALL = 5
    PADDING_NORMAL = 10
    PADDING_LARGE = 15
    
    @classmethod
    def configure_styles(cls, style):
        """Configure ttk styles"""
        
        # Configure TButton
        style.configure('TButton',
                       padding=6,
                       relief='flat',
                       background=cls.PRIMARY_COLOR,
                       foreground='white')
        
        # Configure primary button
        style.configure('Primary.TButton',
                       padding=8,
                       font=(cls.FONT_FAMILY, cls.FONT_SIZE_NORMAL, 'bold'),
                       background=cls.PRIMARY_COLOR)
        
        # Configure success button
        style.configure('Success.TButton',
                       background=cls.SUCCESS_COLOR)
        
        # Configure danger button
        style.configure('Danger.TButton',
                       background=cls.ERROR_COLOR)
        
        # Configure TLabel
        style.configure('TLabel',
                       background=cls.BG_COLOR,
                       foreground=cls.TEXT_COLOR,
                       font=(cls.FONT_FAMILY, cls.FONT_SIZE_NORMAL))
        
        # Header label
        style.configure('Header.TLabel',
                       font=(cls.FONT_FAMILY, cls.FONT_SIZE_HEADER, 'bold'))
        
        # Configure TEntry
        style.configure('TEntry',
                       fieldbackground='white',
                       padding=5)
        
        # Configure TFrame
        style.configure('TFrame',
                       background=cls.BG_COLOR)
        
        style.configure('Card.TFrame',
                       background=cls.CARD_BG,
                       relief='raised')
        
        # Configure TLabelframe
        style.configure('TLabelframe',
                       background=cls.BG_COLOR,
                       foreground=cls.TEXT_COLOR,
                       font=(cls.FONT_FAMILY, cls.FONT_SIZE_NORMAL, 'bold'))
        
        style.configure('TLabelframe.Label',
                       background=cls.BG_COLOR,
                       foreground=cls.PRIMARY_COLOR)