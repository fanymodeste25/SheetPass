# -*- coding: utf-8 -*-
"""
Fusion Sheet Module - Main UI component for SheetPass
Provides spreadsheet viewing and editing capabilities
"""

import sys
import logging
from typing import Optional, List
from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QPushButton, QFileDialog, QMenuBar,
    QMenu, QAction, QMessageBox, QHeaderView, QStatusBar,
    QToolBar, QLabel, QLineEdit, QComboBox
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QIcon, QKeySequence
import csv
import json

# Configure logging
logger = logging.getLogger(__name__)


class fusionSheet(QWidget):
    """
    Main spreadsheet widget for SheetPass application.
    Provides functionality to create, edit, load and save spreadsheet data.
    """

    # Signals
    dataChanged = pyqtSignal()
    fileLoaded = pyqtSignal(str)

    def __init__(self, parent: Optional[QWidget] = None):
        """
        Initialize the fusionSheet widget

        Args:
            parent: Parent widget (optional)
        """
        super().__init__(parent)
        self.current_file: Optional[str] = None
        self.is_modified: bool = False
        self.setup_ui()
        self.setup_connections()
        logger.info("fusionSheet initialized")

    def setup_ui(self):
        """Setup the user interface"""
        self.setWindowTitle("SheetPass - Spreadsheet Manager")
        self.setMinimumSize(800, 600)

        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Create menu bar
        self.menu_bar = self.create_menu_bar()
        main_layout.addWidget(self.menu_bar)

        # Create toolbar
        self.toolbar = self.create_toolbar()
        main_layout.addWidget(self.toolbar)

        # Create search/filter bar
        filter_layout = QHBoxLayout()
        filter_layout.addWidget(QLabel("Search:"))
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Type to search...")
        filter_layout.addWidget(self.search_input)
        filter_layout.addStretch()
        main_layout.addLayout(filter_layout)

        # Create table widget
        self.table = QTableWidget()
        self.table.setRowCount(50)
        self.table.setColumnCount(26)  # A-Z columns like Excel
        self.table.setHorizontalHeaderLabels([chr(65 + i) for i in range(26)])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.table.verticalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QtWidgets.QAbstractItemView.DoubleClicked |
                                   QtWidgets.QAbstractItemView.EditKeyPressed)
        main_layout.addWidget(self.table)

        # Create status bar
        self.status_bar = QStatusBar()
        self.status_label = QLabel("Ready")
        self.status_bar.addWidget(self.status_label)
        self.cell_info_label = QLabel("Cell: A1")
        self.status_bar.addPermanentWidget(self.cell_info_label)
        main_layout.addWidget(self.status_bar)

        # Apply stylesheet for better appearance
        self.apply_stylesheet()

    def create_menu_bar(self) -> QMenuBar:
        """Create and return the menu bar"""
        menu_bar = QMenuBar()

        # File menu
        file_menu = menu_bar.addMenu("&File")

        new_action = QAction("&New", self)
        new_action.setShortcut(QKeySequence.New)
        new_action.triggered.connect(self.new_file)
        file_menu.addAction(new_action)

        open_action = QAction("&Open", self)
        open_action.setShortcut(QKeySequence.Open)
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        save_action = QAction("&Save", self)
        save_action.setShortcut(QKeySequence.Save)
        save_action.triggered.connect(self.save_file)
        file_menu.addAction(save_action)

        save_as_action = QAction("Save &As...", self)
        save_as_action.setShortcut(QKeySequence.SaveAs)
        save_as_action.triggered.connect(self.save_file_as)
        file_menu.addAction(save_as_action)

        file_menu.addSeparator()

        export_csv_action = QAction("Export to &CSV", self)
        export_csv_action.triggered.connect(self.export_csv)
        file_menu.addAction(export_csv_action)

        import_csv_action = QAction("&Import CSV", self)
        import_csv_action.triggered.connect(self.import_csv)
        file_menu.addAction(import_csv_action)

        file_menu.addSeparator()

        exit_action = QAction("E&xit", self)
        exit_action.setShortcut(QKeySequence.Quit)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Edit menu
        edit_menu = menu_bar.addMenu("&Edit")

        clear_action = QAction("&Clear Selection", self)
        clear_action.setShortcut(QKeySequence.Delete)
        clear_action.triggered.connect(self.clear_selection)
        edit_menu.addAction(clear_action)

        clear_all_action = QAction("Clear &All", self)
        clear_all_action.triggered.connect(self.clear_all)
        edit_menu.addAction(clear_all_action)

        # Help menu
        help_menu = menu_bar.addMenu("&Help")

        about_action = QAction("&About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

        return menu_bar

    def create_toolbar(self) -> QToolBar:
        """Create and return the toolbar"""
        toolbar = QToolBar()
        toolbar.setMovable(False)

        # Add row button
        add_row_btn = QPushButton("Add Row")
        add_row_btn.clicked.connect(self.add_row)
        toolbar.addWidget(add_row_btn)

        # Delete row button
        del_row_btn = QPushButton("Delete Row")
        del_row_btn.clicked.connect(self.delete_row)
        toolbar.addWidget(del_row_btn)

        toolbar.addSeparator()

        # Add column button
        add_col_btn = QPushButton("Add Column")
        add_col_btn.clicked.connect(self.add_column)
        toolbar.addWidget(add_col_btn)

        # Delete column button
        del_col_btn = QPushButton("Delete Column")
        del_col_btn.clicked.connect(self.delete_column)
        toolbar.addWidget(del_col_btn)

        return toolbar

    def setup_connections(self):
        """Setup signal connections"""
        self.table.itemChanged.connect(self.on_item_changed)
        self.table.currentCellChanged.connect(self.on_cell_changed)
        self.search_input.textChanged.connect(self.on_search)

    def apply_stylesheet(self):
        """Apply custom stylesheet for better appearance"""
        self.setStyleSheet("""
            QTableWidget {
                gridline-color: #d0d0d0;
                background-color: white;
                alternate-background-color: #f5f5f5;
            }
            QHeaderView::section {
                background-color: #e0e0e0;
                padding: 4px;
                border: 1px solid #c0c0c0;
                font-weight: bold;
            }
            QPushButton {
                padding: 5px 15px;
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 3px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QMenuBar {
                background-color: #f0f0f0;
                border-bottom: 1px solid #c0c0c0;
            }
            QMenuBar::item:selected {
                background-color: #4CAF50;
                color: white;
            }
            QStatusBar {
                background-color: #f0f0f0;
                border-top: 1px solid #c0c0c0;
            }
        """)

    # File operations
    def new_file(self):
        """Create a new spreadsheet"""
        if self.is_modified:
            reply = QMessageBox.question(
                self, 'Save Changes?',
                'Do you want to save changes to the current file?',
                QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel
            )
            if reply == QMessageBox.Yes:
                self.save_file()
            elif reply == QMessageBox.Cancel:
                return

        self.table.clear()
        self.table.setRowCount(50)
        self.table.setColumnCount(26)
        self.table.setHorizontalHeaderLabels([chr(65 + i) for i in range(26)])
        self.current_file = None
        self.is_modified = False
        self.update_status("New file created")
        logger.info("New file created")

    def open_file(self):
        """Open an existing file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open File", "",
            "JSON Files (*.json);;CSV Files (*.csv);;All Files (*)"
        )
        if file_path:
            try:
                if file_path.endswith('.csv'):
                    self.load_csv(file_path)
                elif file_path.endswith('.json'):
                    self.load_json(file_path)
                self.current_file = file_path
                self.is_modified = False
                self.fileLoaded.emit(file_path)
                self.update_status(f"Loaded: {file_path}")
                logger.info(f"File opened: {file_path}")
            except Exception as e:
                logger.error(f"Error opening file: {e}")
                QMessageBox.critical(self, "Error", f"Could not open file: {str(e)}")

    def save_file(self):
        """Save the current file"""
        if self.current_file:
            try:
                self.save_json(self.current_file)
                self.is_modified = False
                self.update_status(f"Saved: {self.current_file}")
                logger.info(f"File saved: {self.current_file}")
            except Exception as e:
                logger.error(f"Error saving file: {e}")
                QMessageBox.critical(self, "Error", f"Could not save file: {str(e)}")
        else:
            self.save_file_as()

    def save_file_as(self):
        """Save the file with a new name"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save File As", "",
            "JSON Files (*.json);;CSV Files (*.csv);;All Files (*)"
        )
        if file_path:
            try:
                if file_path.endswith('.csv'):
                    self.save_csv(file_path)
                else:
                    if not file_path.endswith('.json'):
                        file_path += '.json'
                    self.save_json(file_path)
                self.current_file = file_path
                self.is_modified = False
                self.update_status(f"Saved as: {file_path}")
                logger.info(f"File saved as: {file_path}")
            except Exception as e:
                logger.error(f"Error saving file: {e}")
                QMessageBox.critical(self, "Error", f"Could not save file: {str(e)}")

    def load_json(self, file_path: str):
        """Load data from JSON file"""
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        rows = data.get('rows', 50)
        cols = data.get('cols', 26)
        cells = data.get('cells', {})

        self.table.setRowCount(rows)
        self.table.setColumnCount(cols)

        # Update headers if custom ones exist
        if 'headers' in data:
            self.table.setHorizontalHeaderLabels(data['headers'])

        # Load cell data
        for cell_key, cell_value in cells.items():
            row, col = map(int, cell_key.split(','))
            item = QTableWidgetItem(str(cell_value))
            self.table.setItem(row, col, item)

    def save_json(self, file_path: str):
        """Save data to JSON file"""
        data = {
            'rows': self.table.rowCount(),
            'cols': self.table.columnCount(),
            'cells': {},
            'headers': []
        }

        # Save headers
        for col in range(self.table.columnCount()):
            header = self.table.horizontalHeaderItem(col)
            data['headers'].append(header.text() if header else f"Col{col}")

        # Save cell data
        for row in range(self.table.rowCount()):
            for col in range(self.table.columnCount()):
                item = self.table.item(row, col)
                if item and item.text():
                    data['cells'][f"{row},{col}"] = item.text()

        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def import_csv(self):
        """Import data from CSV file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Import CSV", "", "CSV Files (*.csv);;All Files (*)"
        )
        if file_path:
            try:
                self.load_csv(file_path)
                self.update_status(f"Imported: {file_path}")
                logger.info(f"CSV imported: {file_path}")
            except Exception as e:
                logger.error(f"Error importing CSV: {e}")
                QMessageBox.critical(self, "Error", f"Could not import CSV: {str(e)}")

    def load_csv(self, file_path: str):
        """Load data from CSV file"""
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            data = list(reader)

        if not data:
            return

        self.table.setRowCount(len(data))
        self.table.setColumnCount(len(data[0]))

        for row_idx, row_data in enumerate(data):
            for col_idx, cell_data in enumerate(row_data):
                item = QTableWidgetItem(cell_data)
                self.table.setItem(row_idx, col_idx, item)

    def export_csv(self):
        """Export data to CSV file"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export CSV", "", "CSV Files (*.csv);;All Files (*)"
        )
        if file_path:
            try:
                if not file_path.endswith('.csv'):
                    file_path += '.csv'
                self.save_csv(file_path)
                self.update_status(f"Exported to: {file_path}")
                logger.info(f"CSV exported: {file_path}")
            except Exception as e:
                logger.error(f"Error exporting CSV: {e}")
                QMessageBox.critical(self, "Error", f"Could not export CSV: {str(e)}")

    def save_csv(self, file_path: str):
        """Save data to CSV file"""
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            for row in range(self.table.rowCount()):
                row_data = []
                for col in range(self.table.columnCount()):
                    item = self.table.item(row, col)
                    row_data.append(item.text() if item else '')
                # Only write non-empty rows
                if any(row_data):
                    writer.writerow(row_data)

    # Table operations
    def add_row(self):
        """Add a new row at the end"""
        current_rows = self.table.rowCount()
        self.table.insertRow(current_rows)
        self.update_status(f"Row {current_rows + 1} added")
        logger.debug(f"Row added: {current_rows + 1}")

    def delete_row(self):
        """Delete the currently selected row"""
        current_row = self.table.currentRow()
        if current_row >= 0:
            reply = QMessageBox.question(
                self, 'Delete Row?',
                f'Are you sure you want to delete row {current_row + 1}?',
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.Yes:
                self.table.removeRow(current_row)
                self.update_status(f"Row {current_row + 1} deleted")
                logger.debug(f"Row deleted: {current_row + 1}")
        else:
            QMessageBox.warning(self, "Warning", "Please select a row to delete")

    def add_column(self):
        """Add a new column at the end"""
        current_cols = self.table.columnCount()
        self.table.insertColumn(current_cols)
        header_item = QTableWidgetItem(f"Col{current_cols}")
        self.table.setHorizontalHeaderItem(current_cols, header_item)
        self.update_status(f"Column {current_cols + 1} added")
        logger.debug(f"Column added: {current_cols + 1}")

    def delete_column(self):
        """Delete the currently selected column"""
        current_col = self.table.currentColumn()
        if current_col >= 0:
            reply = QMessageBox.question(
                self, 'Delete Column?',
                f'Are you sure you want to delete column {current_col + 1}?',
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.Yes:
                self.table.removeColumn(current_col)
                self.update_status(f"Column {current_col + 1} deleted")
                logger.debug(f"Column deleted: {current_col + 1}")
        else:
            QMessageBox.warning(self, "Warning", "Please select a column to delete")

    def clear_selection(self):
        """Clear the selected cells"""
        selected_items = self.table.selectedItems()
        for item in selected_items:
            item.setText('')
        self.update_status(f"Cleared {len(selected_items)} cells")

    def clear_all(self):
        """Clear all cells in the table"""
        reply = QMessageBox.question(
            self, 'Clear All?',
            'Are you sure you want to clear all data?',
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.table.clear()
            self.table.setHorizontalHeaderLabels([chr(65 + i) for i in range(self.table.columnCount())])
            self.update_status("All data cleared")
            logger.info("All data cleared")

    # Event handlers
    def on_item_changed(self, item: QTableWidgetItem):
        """Handle item change events"""
        self.is_modified = True
        self.dataChanged.emit()

    def on_cell_changed(self, current_row: int, current_col: int,
                        previous_row: int, previous_col: int):
        """Handle cell selection changes"""
        col_letter = chr(65 + current_col) if current_col < 26 else f"Col{current_col}"
        self.cell_info_label.setText(f"Cell: {col_letter}{current_row + 1}")

    def on_search(self, text: str):
        """Handle search input changes"""
        if not text:
            # Show all items
            for row in range(self.table.rowCount()):
                self.table.setRowHidden(row, False)
            return

        # Hide rows that don't match search
        for row in range(self.table.rowCount()):
            row_matches = False
            for col in range(self.table.columnCount()):
                item = self.table.item(row, col)
                if item and text.lower() in item.text().lower():
                    row_matches = True
                    break
            self.table.setRowHidden(row, not row_matches)

    def update_status(self, message: str):
        """Update the status bar message"""
        self.status_label.setText(message)
        logger.debug(f"Status: {message}")

    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(
            self, "About SheetPass",
            "<h2>SheetPass</h2>"
            "<p>Version 1.0.0</p>"
            "<p>A lightweight spreadsheet manager built with PyQt5.</p>"
            "<p>Features:</p>"
            "<ul>"
            "<li>Create and edit spreadsheets</li>"
            "<li>Import/Export CSV files</li>"
            "<li>Save in JSON format</li>"
            "<li>Search and filter data</li>"
            "</ul>"
        )

    def closeEvent(self, event):
        """Handle window close event"""
        if self.is_modified:
            reply = QMessageBox.question(
                self, 'Save Changes?',
                'Do you want to save changes before closing?',
                QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel
            )
            if reply == QMessageBox.Yes:
                self.save_file()
                event.accept()
            elif reply == QMessageBox.No:
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()
