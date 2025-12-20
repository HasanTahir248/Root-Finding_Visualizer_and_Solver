"""
Root-Finding Visualizer & Solver
Main Application Entry Point

Team Project - Numerical Analysis
Members: [Hassan Tahir, Rizwan Ansar, Sarwan Tanweer, Syed Shaheer Alam]
"""

from src.gui.main_window import RootFinderGUI
from src.utils.logger import setup_logger
import sys

def main():
    """Initialize and run the application"""
    try:
        # Setup logging
        logger = setup_logger()
        logger.info("Starting Root-Finding Visualizer Application")
        
        # Create main window (RootFinderGUI inherits from ctk.CTk, so it creates its own root)
        app = RootFinderGUI()
        
        # Run application
        app.mainloop()
        
    except Exception as e:
        print(f"Fatal error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()