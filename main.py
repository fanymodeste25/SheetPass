# -*- coding: utf-8 -*-
"""
SheetPass - Main Application Entry Point
A lightweight spreadsheet manager built with PyQt5
"""

import sys
import logging
from PyQt5 import QtWidgets, QtCore
from fichier.fusion import fusionSheet


def setup_logging():
    """Configure logging for the application"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('sheetpass.log'),
            logging.StreamHandler()
        ]
    )


def main():
    """Main application entry point"""
    try:
        # Setup logging
        setup_logging()
        logger = logging.getLogger(__name__)
        logger.info("Starting SheetPass application")

        # Enable High DPI scaling
        QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
        QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True)

        # Create application
        app = QtWidgets.QApplication(sys.argv)
        app.setApplicationName("SheetPass")
        app.setApplicationVersion("1.0.0")
        app.setOrganizationName("SheetPass Team")

        # Create and show main window
        ui = fusionSheet()
        ui.showMaximized()

        logger.info("Application window displayed")

        # Execute application
        exit_code = app.exec_()
        logger.info(f"Application exiting with code: {exit_code}")
        sys.exit(exit_code)

    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        QtWidgets.QMessageBox.critical(
            None,
            "Fatal Error",
            f"An unexpected error occurred:\n{str(e)}\n\nCheck sheetpass.log for details."
        )
        sys.exit(1)


if __name__ == "__main__":
    main()

