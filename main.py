# -*- coding: utf-8 -*-
"""
SheetPass - PyQt5 Spreadsheet Application
Main entry point
"""
import sys
from PyQt5 import QtWidgets

# Add src directory to Python path
sys.path.insert(0, 'src')

from fichier.fusion import fusionSheet

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ui = fusionSheet()
    ui.showMaximized()
    sys.exit(app.exec_())

