# -*- coding: utf-8 -*-
"""
Fusion module - Main spreadsheet fusion interface
"""
from PyQt5 import QtWidgets, QtCore, QtGui


class fusionSheet(QtWidgets.QMainWindow):
    """Main window for SheetPass spreadsheet application"""

    def __init__(self, parent=None):
        super(fusionSheet, self).__init__(parent)
        self.setupUi()

    def setupUi(self):
        """Setup the user interface"""
        self.setWindowTitle("SheetPass - PyQt5 Spreadsheet")
        self.setGeometry(100, 100, 1024, 768)

        # Create central widget
        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)

        # Create layout
        layout = QtWidgets.QVBoxLayout(central_widget)

        # Create spreadsheet (table widget)
        self.tableWidget = QtWidgets.QTableWidget()
        self.tableWidget.setRowCount(100)
        self.tableWidget.setColumnCount(26)

        # Set column headers (A, B, C, ...)
        headers = [chr(65 + i) for i in range(26)]
        self.tableWidget.setHorizontalHeaderLabels(headers)

        layout.addWidget(self.tableWidget)

        # Create menu bar
        self.createMenuBar()

        # Create status bar
        self.statusBar = QtWidgets.QStatusBar()
        self.setStatusBar(self.statusBar)
        self.statusBar.showMessage("Ready")

    def createMenuBar(self):
        """Create the menu bar"""
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu("&Fichier")

        open_action = QtWidgets.QAction("&Ouvrir", self)
        open_action.setShortcut("Ctrl+O")
        file_menu.addAction(open_action)

        save_action = QtWidgets.QAction("&Enregistrer", self)
        save_action.setShortcut("Ctrl+S")
        file_menu.addAction(save_action)

        file_menu.addSeparator()

        exit_action = QtWidgets.QAction("&Quitter", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Edit menu
        edit_menu = menubar.addMenu("&Édition")

        copy_action = QtWidgets.QAction("&Copier", self)
        copy_action.setShortcut("Ctrl+C")
        edit_menu.addAction(copy_action)

        paste_action = QtWidgets.QAction("&Coller", self)
        paste_action.setShortcut("Ctrl+V")
        edit_menu.addAction(paste_action)
