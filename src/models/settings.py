"""
Application settings and configuration
"""

import yaml
import os

class AppSettings:
    """Application settings manager"""
    
    DEFAULT_SETTINGS = {
        'theme': 'light',
        'default_tolerance': 1e-6,
        'default_max_iterations': 50,
        'plot_dpi': 100,
        'export_directory': './exports',
        'show_grid': True,
        'auto_zoom': True,
        'decimal_places': 6
    }
    
    def __init__(self, config_file='config.yaml'):
        self.config_file = config_file
        self.settings = self.load_settings()
    
    def load_settings(self):
        """Load settings from file or use defaults"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    loaded = yaml.safe_load(f)
                    return {**self.DEFAULT_SETTINGS, **loaded}
            except Exception:
                pass
        return self.DEFAULT_SETTINGS.copy()
    
    def save_settings(self):
        """Save current settings to file"""
        try:
            with open(self.config_file, 'w') as f:
                yaml.dump(self.settings, f, default_flow_style=False)
        except Exception as e:
            print(f"Failed to save settings: {e}")
    
    def get(self, key, default=None):
        """Get setting value"""
        return self.settings.get(key, default)
    
    def set(self, key, value):
        """Set setting value"""
        self.settings[key] = value
    
    def reset_to_defaults(self):
        """Reset all settings to defaults"""
        self.settings = self.DEFAULT_SETTINGS.copy()