# -*- coding: utf-8 -*-
"""
SheetPass - Éditeur Excel moderne avec PyQt5
Classe fusionSheet - Interface principale de l'éditeur
"""

import sys
import os
import csv
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import Qt, QPoint, QRect
from PyQt5.QtWidgets import (QMainWindow, QTableWidget, QTableWidgetItem,
                             QVBoxLayout, QHBoxLayout, QWidget, QFileDialog,
                             QMessageBox, QApplication, QMenuBar, QMenu, QAction,
                             QToolBar, QLineEdit, QLabel, QTabWidget, QInputDialog,
                             QFontComboBox, QSpinBox, QColorDialog, QComboBox)
from PyQt5.QtGui import QFont, QColor, QBrush, QIcon, QKeySequence


class ExcelTable(QTableWidget):
    """Table personnalisée pour l'édition de style Excel"""

    def __init__(self, rows=100, cols=26, parent=None):
        super().__init__(rows, cols, parent)
        self.setup_table()
        self.clipboard_data = []
        self.is_formula_mode = False

    def setup_table(self):
        """Configure la table avec des en-têtes de style Excel"""
        # En-têtes de colonnes (A, B, C, ...)
        headers = [self.column_letter(i) for i in range(self.columnCount())]
        self.setHorizontalHeaderLabels(headers)

        # En-têtes de lignes (1, 2, 3, ...)
        self.setVerticalHeaderLabels([str(i + 1) for i in range(self.rowCount())])

        # Permettre la sélection de plusieurs cellules
        self.setSelectionMode(QTableWidget.ContiguousSelection)

        # Autoriser l'édition
        self.setEditTriggers(QTableWidget.DoubleClicked | QTableWidget.EditKeyPressed | QTableWidget.AnyKeyPressed)

        # Définir des tailles par défaut
        for i in range(self.columnCount()):
            self.setColumnWidth(i, 100)

        for i in range(self.rowCount()):
            self.setRowHeight(i, 25)

        # Connecter les signaux
        self.itemChanged.connect(self.on_item_changed)

    @staticmethod
    def column_letter(col_num):
        """Convertit un numéro de colonne en lettre Excel (0->A, 25->Z, 26->AA)"""
        result = ""
        while col_num >= 0:
            result = chr(col_num % 26 + 65) + result
            col_num = col_num // 26 - 1
        return result

    def on_item_changed(self, item):
        """Gère les changements dans les cellules (formules, etc.)"""
        if item and item.text().startswith('='):
            # C'est une formule
            try:
                formula = item.text()[1:]  # Enlever le '='
                result = self.evaluate_formula(formula)
                item.setData(Qt.UserRole, item.text())  # Stocker la formule
                item.setText(str(result))
                item.setForeground(QBrush(QColor(0, 0, 255)))  # Bleu pour les formules
            except Exception as e:
                item.setBackground(QBrush(QColor(255, 200, 200)))  # Rouge clair pour erreurs
                item.setToolTip(f"Erreur: {str(e)}")

    def evaluate_formula(self, formula):
        """Évalue une formule simple (addition, soustraction, etc.)"""
        # Remplacer les références de cellules par leurs valeurs
        import re

        def get_cell_value(match):
            cell_ref = match.group(0)
            # Parser A1, B2, etc.
            col_letter = ''.join([c for c in cell_ref if c.isalpha()])
            row_num = int(''.join([c for c in cell_ref if c.isdigit()])) - 1
            col_num = sum((ord(c) - 64) * (26 ** i) for i, c in enumerate(reversed(col_letter.upper()))) - 1

            if 0 <= row_num < self.rowCount() and 0 <= col_num < self.columnCount():
                item = self.item(row_num, col_num)
                if item:
                    # Si c'est une formule, obtenir le résultat calculé
                    stored_formula = item.data(Qt.UserRole)
                    if stored_formula:
                        return item.text()
                    try:
                        return str(float(item.text()))
                    except:
                        return "0"
            return "0"

        # Remplacer les références de cellules
        formula = re.sub(r'[A-Z]+\d+', get_cell_value, formula)

        # Fonctions simples
        formula = formula.replace('SUM(', 'sum([')
        formula = formula.replace(')', '])')

        # Évaluer de manière sécurisée
        try:
            result = eval(formula, {"__builtins__": {}}, {"sum": sum, "max": max, "min": min, "abs": abs})
            return round(result, 2) if isinstance(result, float) else result
        except:
            return "#ERREUR"

    def keyPressEvent(self, event):
        """Gère les raccourcis clavier"""
        if event.matches(QKeySequence.Copy):
            self.copy_selection()
        elif event.matches(QKeySequence.Paste):
            self.paste_selection()
        elif event.matches(QKeySequence.Cut):
            self.cut_selection()
        elif event.key() == Qt.Key_Delete:
            self.delete_selection()
        else:
            super().keyPressEvent(event)

    def copy_selection(self):
        """Copie la sélection dans le presse-papiers"""
        selection = self.selectedRanges()
        if not selection:
            return

        selected_range = selection[0]
        self.clipboard_data = []

        for row in range(selected_range.topRow(), selected_range.bottomRow() + 1):
            row_data = []
            for col in range(selected_range.leftColumn(), selected_range.rightColumn() + 1):
                item = self.item(row, col)
                # Préserver la formule si elle existe
                formula = item.data(Qt.UserRole) if item else None
                text = formula if formula else (item.text() if item else "")
                row_data.append(text)
            self.clipboard_data.append(row_data)

        # Aussi copier dans le presse-papiers système
        clipboard_text = '\n'.join(['\t'.join(row) for row in self.clipboard_data])
        QApplication.clipboard().setText(clipboard_text)

    def paste_selection(self):
        """Colle depuis le presse-papiers"""
        if not self.clipboard_data:
            # Essayer depuis le presse-papiers système
            text = QApplication.clipboard().text()
            if text:
                self.clipboard_data = [row.split('\t') for row in text.split('\n')]

        if not self.clipboard_data:
            return

        current_row = self.currentRow()
        current_col = self.currentColumn()

        for i, row_data in enumerate(self.clipboard_data):
            for j, cell_data in enumerate(row_data):
                row = current_row + i
                col = current_col + j

                if row < self.rowCount() and col < self.columnCount():
                    item = QTableWidgetItem(str(cell_data))
                    self.setItem(row, col, item)

    def cut_selection(self):
        """Coupe la sélection"""
        self.copy_selection()
        self.delete_selection()

    def delete_selection(self):
        """Supprime le contenu de la sélection"""
        selection = self.selectedRanges()
        if not selection:
            return

        selected_range = selection[0]
        for row in range(selected_range.topRow(), selected_range.bottomRow() + 1):
            for col in range(selected_range.leftColumn(), selected_range.rightColumn() + 1):
                item = self.item(row, col)
                if item:
                    item.setText("")
                    item.setData(Qt.UserRole, None)
                    item.setBackground(QBrush(QColor(255, 255, 255)))
                    item.setForeground(QBrush(QColor(0, 0, 0)))


class fusionSheet(QMainWindow):
    """Classe principale de l'éditeur Excel SheetPass"""

    def __init__(self):
        super().__init__()
        self.current_file = None
        self.is_modified = False
        self.init_ui()

    def init_ui(self):
        """Initialise l'interface utilisateur"""
        self.setWindowTitle("SheetPass - Éditeur Excel")
        self.setGeometry(100, 100, 1200, 800)

        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout principal
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Créer la barre de menu
        self.create_menu_bar()

        # Créer la barre d'outils
        self.create_toolbar()

        # Barre de formule
        formula_layout = QHBoxLayout()
        formula_layout.addWidget(QLabel("Cellule:"))
        self.cell_label = QLabel("A1")
        self.cell_label.setMinimumWidth(50)
        formula_layout.addWidget(self.cell_label)

        formula_layout.addWidget(QLabel("Formule:"))
        self.formula_bar = QLineEdit()
        self.formula_bar.returnPressed.connect(self.apply_formula)
        formula_layout.addWidget(self.formula_bar)

        main_layout.addLayout(formula_layout)

        # Onglets pour plusieurs feuilles
        self.tab_widget = QTabWidget()
        self.tab_widget.setTabsClosable(True)
        self.tab_widget.tabCloseRequested.connect(self.close_sheet)
        self.tab_widget.currentChanged.connect(self.on_tab_changed)

        # Créer la première feuille
        self.add_new_sheet("Feuille1")

        main_layout.addWidget(self.tab_widget)

        # Bouton pour ajouter une feuille
        add_sheet_btn = QtWidgets.QPushButton("+ Nouvelle Feuille")
        add_sheet_btn.clicked.connect(lambda: self.add_new_sheet())
        main_layout.addWidget(add_sheet_btn)

        # Barre de statut
        self.status_bar = self.statusBar()
        self.status_bar.showMessage("Prêt")

        # Connecter le changement de sélection
        self.connect_current_table_signals()

    def create_menu_bar(self):
        """Crée la barre de menu"""
        menubar = self.menuBar()

        # Menu Fichier
        file_menu = menubar.addMenu("&Fichier")

        new_action = QAction("&Nouveau", self)
        new_action.setShortcut("Ctrl+N")
        new_action.triggered.connect(self.new_file)
        file_menu.addAction(new_action)

        open_action = QAction("&Ouvrir...", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        save_action = QAction("&Enregistrer", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(self.save_file)
        file_menu.addAction(save_action)

        save_as_action = QAction("Enregistrer &sous...", self)
        save_as_action.setShortcut("Ctrl+Shift+S")
        save_as_action.triggered.connect(self.save_file_as)
        file_menu.addAction(save_as_action)

        file_menu.addSeparator()

        export_csv_action = QAction("Exporter en CSV...", self)
        export_csv_action.triggered.connect(self.export_csv)
        file_menu.addAction(export_csv_action)

        file_menu.addSeparator()

        quit_action = QAction("&Quitter", self)
        quit_action.setShortcut("Ctrl+Q")
        quit_action.triggered.connect(self.close)
        file_menu.addAction(quit_action)

        # Menu Édition
        edit_menu = menubar.addMenu("&Édition")

        copy_action = QAction("&Copier", self)
        copy_action.setShortcut("Ctrl+C")
        copy_action.triggered.connect(self.copy_cells)
        edit_menu.addAction(copy_action)

        paste_action = QAction("Co&ller", self)
        paste_action.setShortcut("Ctrl+V")
        paste_action.triggered.connect(self.paste_cells)
        edit_menu.addAction(paste_action)

        cut_action = QAction("Co&uper", self)
        cut_action.setShortcut("Ctrl+X")
        cut_action.triggered.connect(self.cut_cells)
        edit_menu.addAction(cut_action)

        delete_action = QAction("&Supprimer", self)
        delete_action.setShortcut("Delete")
        delete_action.triggered.connect(self.delete_cells)
        edit_menu.addAction(delete_action)

        edit_menu.addSeparator()

        find_action = QAction("&Rechercher...", self)
        find_action.setShortcut("Ctrl+F")
        find_action.triggered.connect(self.find_text)
        edit_menu.addAction(find_action)

        # Menu Format
        format_menu = menubar.addMenu("F&ormat")

        bold_action = QAction("&Gras", self)
        bold_action.setShortcut("Ctrl+B")
        bold_action.triggered.connect(self.toggle_bold)
        format_menu.addAction(bold_action)

        italic_action = QAction("&Italique", self)
        italic_action.setShortcut("Ctrl+I")
        italic_action.triggered.connect(self.toggle_italic)
        format_menu.addAction(italic_action)

        format_menu.addSeparator()

        bg_color_action = QAction("Couleur d'arrière-plan...", self)
        bg_color_action.triggered.connect(self.change_bg_color)
        format_menu.addAction(bg_color_action)

        text_color_action = QAction("Couleur de texte...", self)
        text_color_action.triggered.connect(self.change_text_color)
        format_menu.addAction(text_color_action)

        # Menu Insertion
        insert_menu = menubar.addMenu("&Insertion")

        insert_row_action = QAction("Insérer une &ligne", self)
        insert_row_action.triggered.connect(self.insert_row)
        insert_menu.addAction(insert_row_action)

        insert_col_action = QAction("Insérer une &colonne", self)
        insert_col_action.triggered.connect(self.insert_column)
        insert_menu.addAction(insert_col_action)

        # Menu Aide
        help_menu = menubar.addMenu("&Aide")

        about_action = QAction("À &propos", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

    def create_toolbar(self):
        """Crée la barre d'outils"""
        toolbar = QToolBar("Outils principaux")
        toolbar.setIconSize(QtCore.QSize(24, 24))
        self.addToolBar(toolbar)

        # Bouton Nouveau
        new_btn = QAction("Nouveau", self)
        new_btn.triggered.connect(self.new_file)
        toolbar.addAction(new_btn)

        # Bouton Ouvrir
        open_btn = QAction("Ouvrir", self)
        open_btn.triggered.connect(self.open_file)
        toolbar.addAction(open_btn)

        # Bouton Enregistrer
        save_btn = QAction("Enregistrer", self)
        save_btn.triggered.connect(self.save_file)
        toolbar.addAction(save_btn)

        toolbar.addSeparator()

        # Sélecteur de police
        toolbar.addWidget(QLabel(" Police: "))
        self.font_combo = QFontComboBox()
        self.font_combo.currentFontChanged.connect(self.change_font)
        toolbar.addWidget(self.font_combo)

        # Taille de police
        toolbar.addWidget(QLabel(" Taille: "))
        self.font_size = QSpinBox()
        self.font_size.setValue(10)
        self.font_size.setMinimum(6)
        self.font_size.setMaximum(72)
        self.font_size.valueChanged.connect(self.change_font_size)
        toolbar.addWidget(self.font_size)

        toolbar.addSeparator()

        # Bouton Gras
        bold_btn = QAction("G", self)
        font = QFont()
        font.setBold(True)
        bold_btn.setFont(font)
        bold_btn.triggered.connect(self.toggle_bold)
        toolbar.addAction(bold_btn)

        # Bouton Italique
        italic_btn = QAction("I", self)
        font = QFont()
        font.setItalic(True)
        italic_btn.setFont(font)
        italic_btn.triggered.connect(self.toggle_italic)
        toolbar.addAction(italic_btn)

        toolbar.addSeparator()

        # Alignement
        toolbar.addWidget(QLabel(" Alignement: "))
        self.align_combo = QComboBox()
        self.align_combo.addItems(["Gauche", "Centre", "Droite"])
        self.align_combo.currentTextChanged.connect(self.change_alignment)
        toolbar.addWidget(self.align_combo)

    def get_current_table(self):
        """Retourne la table actuellement active"""
        return self.tab_widget.currentWidget()

    def add_new_sheet(self, name=None):
        """Ajoute une nouvelle feuille"""
        if name is None:
            name = f"Feuille{self.tab_widget.count() + 1}"

        table = ExcelTable(100, 26)
        self.tab_widget.addTab(table, name)
        self.tab_widget.setCurrentWidget(table)
        self.connect_current_table_signals()

    def close_sheet(self, index):
        """Ferme une feuille"""
        if self.tab_widget.count() > 1:
            self.tab_widget.removeTab(index)
        else:
            QMessageBox.warning(self, "Attention", "Vous devez avoir au moins une feuille!")

    def on_tab_changed(self, index):
        """Appelé quand on change d'onglet"""
        self.connect_current_table_signals()

    def connect_current_table_signals(self):
        """Connecte les signaux de la table courante"""
        table = self.get_current_table()
        if table:
            table.itemSelectionChanged.connect(self.on_selection_changed)

    def on_selection_changed(self):
        """Met à jour la barre de formule quand la sélection change"""
        table = self.get_current_table()
        if not table:
            return

        current_item = table.currentItem()
        if current_item:
            row = table.currentRow()
            col = table.currentColumn()
            cell_ref = f"{table.column_letter(col)}{row + 1}"
            self.cell_label.setText(cell_ref)

            # Afficher la formule si elle existe
            formula = current_item.data(Qt.UserRole)
            self.formula_bar.setText(formula if formula else current_item.text())

    def apply_formula(self):
        """Applique la formule de la barre de formule"""
        table = self.get_current_table()
        if not table:
            return

        current_item = table.currentItem()
        if current_item:
            text = self.formula_bar.text()
            current_item.setText(text)
            self.is_modified = True

    # Actions de fichier
    def new_file(self):
        """Crée un nouveau fichier"""
        if self.is_modified:
            reply = QMessageBox.question(self, "Enregistrer?",
                                       "Voulez-vous enregistrer les modifications?",
                                       QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel)
            if reply == QMessageBox.Yes:
                self.save_file()
            elif reply == QMessageBox.Cancel:
                return

        # Réinitialiser
        self.tab_widget.clear()
        self.add_new_sheet("Feuille1")
        self.current_file = None
        self.is_modified = False
        self.setWindowTitle("SheetPass - Éditeur Excel")

    def open_file(self):
        """Ouvre un fichier Excel ou CSV"""
        filename, _ = QFileDialog.getOpenFileName(
            self, "Ouvrir un fichier", "",
            "Fichiers Excel (*.xlsx *.xls);;Fichiers CSV (*.csv);;Tous les fichiers (*.*)"
        )

        if filename:
            try:
                if filename.endswith('.csv'):
                    self.load_csv(filename)
                else:
                    self.load_excel(filename)

                self.current_file = filename
                self.is_modified = False
                self.setWindowTitle(f"SheetPass - {os.path.basename(filename)}")
                self.status_bar.showMessage(f"Fichier ouvert: {filename}")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Impossible d'ouvrir le fichier:\n{str(e)}")

    def load_csv(self, filename):
        """Charge un fichier CSV"""
        self.tab_widget.clear()
        table = ExcelTable(100, 26)

        with open(filename, 'r', encoding='utf-8-sig') as f:
            reader = csv.reader(f)
            data = list(reader)

        if data:
            # Ajuster la taille de la table
            table.setRowCount(max(len(data), 100))
            table.setColumnCount(max(max(len(row) for row in data), 26))

            # Remplir les données
            for i, row in enumerate(data):
                for j, cell in enumerate(row):
                    item = QTableWidgetItem(str(cell))
                    table.setItem(i, j, item)

        self.tab_widget.addTab(table, "Feuille1")
        self.connect_current_table_signals()

    def load_excel(self, filename):
        """Charge un fichier Excel"""
        try:
            import openpyxl

            wb = openpyxl.load_workbook(filename)
            self.tab_widget.clear()

            for sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
                table = ExcelTable(max(ws.max_row, 100), max(ws.max_column, 26))

                # Remplir les données
                for row_idx, row in enumerate(ws.iter_rows(values_only=True)):
                    for col_idx, cell_value in enumerate(row):
                        if cell_value is not None:
                            item = QTableWidgetItem(str(cell_value))
                            table.setItem(row_idx, col_idx, item)

                self.tab_widget.addTab(table, sheet_name)

            self.connect_current_table_signals()

        except ImportError:
            QMessageBox.warning(self, "Module manquant",
                              "Le module openpyxl n'est pas installé.\n"
                              "Installez-le avec: pip install openpyxl")

    def save_file(self):
        """Enregistre le fichier"""
        if self.current_file:
            self.save_to_file(self.current_file)
        else:
            self.save_file_as()

    def save_file_as(self):
        """Enregistre le fichier sous un nouveau nom"""
        filename, _ = QFileDialog.getSaveFileName(
            self, "Enregistrer sous", "",
            "Fichiers Excel (*.xlsx);;Fichiers CSV (*.csv);;Tous les fichiers (*.*)"
        )

        if filename:
            self.save_to_file(filename)
            self.current_file = filename
            self.setWindowTitle(f"SheetPass - {os.path.basename(filename)}")

    def save_to_file(self, filename):
        """Enregistre dans un fichier"""
        try:
            if filename.endswith('.csv'):
                self.save_csv(filename)
            else:
                self.save_excel(filename)

            self.is_modified = False
            self.status_bar.showMessage(f"Fichier enregistré: {filename}")
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Impossible d'enregistrer le fichier:\n{str(e)}")

    def save_csv(self, filename):
        """Enregistre en CSV"""
        table = self.get_current_table()
        if not table:
            return

        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)

            for row in range(table.rowCount()):
                row_data = []
                has_data = False
                for col in range(table.columnCount()):
                    item = table.item(row, col)
                    text = item.text() if item else ""
                    if text:
                        has_data = True
                    row_data.append(text)

                if has_data:
                    writer.writerow(row_data)

    def save_excel(self, filename):
        """Enregistre en Excel"""
        try:
            import openpyxl

            wb = openpyxl.Workbook()
            wb.remove(wb.active)  # Supprimer la feuille par défaut

            for i in range(self.tab_widget.count()):
                table = self.tab_widget.widget(i)
                sheet_name = self.tab_widget.tabText(i)
                ws = wb.create_sheet(title=sheet_name)

                for row in range(table.rowCount()):
                    for col in range(table.columnCount()):
                        item = table.item(row, col)
                        if item and item.text():
                            # Utiliser la formule si elle existe
                            formula = item.data(Qt.UserRole)
                            value = formula if formula else item.text()
                            ws.cell(row + 1, col + 1, value)

            wb.save(filename)

        except ImportError:
            QMessageBox.warning(self, "Module manquant",
                              "Le module openpyxl n'est pas installé.\n"
                              "Installez-le avec: pip install openpyxl")

    def export_csv(self):
        """Exporte la feuille courante en CSV"""
        filename, _ = QFileDialog.getSaveFileName(
            self, "Exporter en CSV", "", "Fichiers CSV (*.csv)"
        )

        if filename:
            self.save_csv(filename)

    # Actions d'édition
    def copy_cells(self):
        """Copie les cellules sélectionnées"""
        table = self.get_current_table()
        if table:
            table.copy_selection()

    def paste_cells(self):
        """Colle les cellules"""
        table = self.get_current_table()
        if table:
            table.paste_selection()
            self.is_modified = True

    def cut_cells(self):
        """Coupe les cellules"""
        table = self.get_current_table()
        if table:
            table.cut_selection()
            self.is_modified = True

    def delete_cells(self):
        """Supprime le contenu des cellules"""
        table = self.get_current_table()
        if table:
            table.delete_selection()
            self.is_modified = True

    def find_text(self):
        """Recherche du texte"""
        text, ok = QInputDialog.getText(self, "Rechercher", "Texte à rechercher:")
        if ok and text:
            table = self.get_current_table()
            if table:
                items = table.findItems(text, Qt.MatchContains)
                if items:
                    table.setCurrentItem(items[0])
                    self.status_bar.showMessage(f"Trouvé {len(items)} occurrence(s)")
                else:
                    QMessageBox.information(self, "Recherche", "Texte non trouvé")

    # Actions de formatage
    def toggle_bold(self):
        """Active/désactive le gras"""
        table = self.get_current_table()
        if not table:
            return

        for item in table.selectedItems():
            font = item.font()
            font.setBold(not font.bold())
            item.setFont(font)
        self.is_modified = True

    def toggle_italic(self):
        """Active/désactive l'italique"""
        table = self.get_current_table()
        if not table:
            return

        for item in table.selectedItems():
            font = item.font()
            font.setItalic(not font.italic())
            item.setFont(font)
        self.is_modified = True

    def change_font(self, font):
        """Change la police"""
        table = self.get_current_table()
        if not table:
            return

        for item in table.selectedItems():
            item_font = item.font()
            item_font.setFamily(font.family())
            item.setFont(item_font)
        self.is_modified = True

    def change_font_size(self, size):
        """Change la taille de police"""
        table = self.get_current_table()
        if not table:
            return

        for item in table.selectedItems():
            font = item.font()
            font.setPointSize(size)
            item.setFont(font)
        self.is_modified = True

    def change_bg_color(self):
        """Change la couleur d'arrière-plan"""
        color = QColorDialog.getColor()
        if color.isValid():
            table = self.get_current_table()
            if table:
                for item in table.selectedItems():
                    item.setBackground(QBrush(color))
                self.is_modified = True

    def change_text_color(self):
        """Change la couleur du texte"""
        color = QColorDialog.getColor()
        if color.isValid():
            table = self.get_current_table()
            if table:
                for item in table.selectedItems():
                    item.setForeground(QBrush(color))
                self.is_modified = True

    def change_alignment(self, alignment):
        """Change l'alignement"""
        table = self.get_current_table()
        if not table:
            return

        align_map = {
            "Gauche": Qt.AlignLeft,
            "Centre": Qt.AlignCenter,
            "Droite": Qt.AlignRight
        }

        qt_align = align_map.get(alignment, Qt.AlignLeft)

        for item in table.selectedItems():
            item.setTextAlignment(qt_align | Qt.AlignVCenter)
        self.is_modified = True

    # Actions d'insertion
    def insert_row(self):
        """Insère une ligne"""
        table = self.get_current_table()
        if table:
            row = table.currentRow()
            table.insertRow(row)
            self.is_modified = True

    def insert_column(self):
        """Insère une colonne"""
        table = self.get_current_table()
        if table:
            col = table.currentColumn()
            table.insertColumn(col)
            # Mettre à jour les en-têtes
            headers = [table.column_letter(i) for i in range(table.columnCount())]
            table.setHorizontalHeaderLabels(headers)
            self.is_modified = True

    def show_about(self):
        """Affiche la boîte À propos"""
        QMessageBox.about(self, "À propos de SheetPass",
                         "<h2>SheetPass</h2>"
                         "<p>Éditeur de feuilles de calcul moderne</p>"
                         "<p>Version 1.0.0</p>"
                         "<p>Développé avec PyQt5</p>"
                         "<p><b>Fonctionnalités:</b></p>"
                         "<ul>"
                         "<li>Édition de feuilles de calcul</li>"
                         "<li>Support Excel (.xlsx) et CSV</li>"
                         "<li>Formules de base (=A1+B1, =SUM(A1:A10), etc.)</li>"
                         "<li>Formatage de cellules</li>"
                         "<li>Multi-feuilles</li>"
                         "<li>Copier/Coller</li>"
                         "</ul>")

    def closeEvent(self, event):
        """Gère la fermeture de l'application"""
        if self.is_modified:
            reply = QMessageBox.question(self, "Enregistrer?",
                                       "Voulez-vous enregistrer les modifications avant de quitter?",
                                       QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel)
            if reply == QMessageBox.Yes:
                self.save_file()
                event.accept()
            elif reply == QMessageBox.No:
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()
