"""
Root-Finding Visualizer & Solver
Main Application Entry Point

Team Project - Numerical Analysis
Members: [Member 1, Member 2, Member 3, Member 4]
"""

import tkinter as tk
from src.gui.main_window import RootFinderGUI
from src.utils.logger import setup_logger
import sys

def main():
    """Initialize and run the application"""
    try:
        # Setup logging
        logger = setup_logger()
        logger.info("Starting Root-Finding Visualizer Application")
        
        # Create main window
        root = tk.Tk()
        app = RootFinderGUI(root)
        
        # Run application
        root.mainloop()
        
    except Exception as e:
        print(f"Fatal error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()