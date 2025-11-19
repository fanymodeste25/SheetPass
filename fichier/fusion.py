# -*- coding: utf-8 -*-
"""
Module de fusion pour l'interface SheetPass avec formules actuarielles
"""

from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtWidgets import (QMainWindow, QTableWidget, QTableWidgetItem,
                             QVBoxLayout, QHBoxLayout, QWidget, QPushButton,
                             QLabel, QLineEdit, QComboBox, QGroupBox, QMessageBox,
                             QTextEdit, QTabWidget)
from PyQt5.QtCore import Qt
from .actuarial import ActuarialFormulas


class fusionSheet(QMainWindow):
    """Fenêtre principale de l'application SheetPass avec formules actuarielles"""

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        """Initialise l'interface utilisateur"""
        self.setWindowTitle("SheetPass - Calculateur Actuariel")
        self.setGeometry(100, 100, 1200, 800)

        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout principal
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        # Titre
        title = QLabel("Calculateur de Formules Actuarielles")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold; padding: 10px;")
        main_layout.addWidget(title)

        # Tabs pour différentes catégories de formules
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)

        # Onglet Annuités
        self.create_annuities_tab()

        # Onglet Assurances Vie
        self.create_life_insurance_tab()

        # Onglet Taux d'intérêt
        self.create_interest_rate_tab()

        # Onglet Mortalité
        self.create_mortality_tab()

        # Zone de résultats
        self.create_results_area(main_layout)

    def create_annuities_tab(self):
        """Crée l'onglet pour les calculs d'annuités"""
        tab = QWidget()
        layout = QVBoxLayout()
        tab.setLayout(layout)

        # Groupe Annuité Immédiate
        group1 = QGroupBox("Annuité Immédiate")
        group1_layout = QVBoxLayout()

        h_layout1 = QHBoxLayout()
        h_layout1.addWidget(QLabel("Taux d'intérêt (i):"))
        self.annuity_imm_rate = QLineEdit("0.05")
        h_layout1.addWidget(self.annuity_imm_rate)
        h_layout1.addWidget(QLabel("Nombre de périodes (n):"))
        self.annuity_imm_periods = QLineEdit("10")
        h_layout1.addWidget(self.annuity_imm_periods)

        btn1 = QPushButton("Calculer Valeur Actuelle")
        btn1.clicked.connect(self.calc_annuity_immediate_pv)

        btn2 = QPushButton("Calculer Valeur Future")
        btn2.clicked.connect(self.calc_annuity_immediate_fv)

        group1_layout.addLayout(h_layout1)
        group1_layout.addWidget(btn1)
        group1_layout.addWidget(btn2)
        group1.setLayout(group1_layout)
        layout.addWidget(group1)

        # Groupe Annuité Anticipée
        group2 = QGroupBox("Annuité Anticipée")
        group2_layout = QVBoxLayout()

        h_layout2 = QHBoxLayout()
        h_layout2.addWidget(QLabel("Taux d'intérêt (i):"))
        self.annuity_due_rate = QLineEdit("0.05")
        h_layout2.addWidget(self.annuity_due_rate)
        h_layout2.addWidget(QLabel("Nombre de périodes (n):"))
        self.annuity_due_periods = QLineEdit("10")
        h_layout2.addWidget(self.annuity_due_periods)

        btn3 = QPushButton("Calculer Valeur Actuelle")
        btn3.clicked.connect(self.calc_annuity_due_pv)

        btn4 = QPushButton("Calculer Valeur Future")
        btn4.clicked.connect(self.calc_annuity_due_fv)

        group2_layout.addLayout(h_layout2)
        group2_layout.addWidget(btn3)
        group2_layout.addWidget(btn4)
        group2.setLayout(group2_layout)
        layout.addWidget(group2)

        # Groupe Perpétuité
        group3 = QGroupBox("Perpétuité")
        group3_layout = QVBoxLayout()

        h_layout3 = QHBoxLayout()
        h_layout3.addWidget(QLabel("Taux d'intérêt (i):"))
        self.perpetuity_rate = QLineEdit("0.05")
        h_layout3.addWidget(self.perpetuity_rate)

        btn5 = QPushButton("Calculer Perpétuité Immédiate")
        btn5.clicked.connect(self.calc_perpetuity_immediate)

        btn6 = QPushButton("Calculer Perpétuité Anticipée")
        btn6.clicked.connect(self.calc_perpetuity_due)

        group3_layout.addLayout(h_layout3)
        group3_layout.addWidget(btn5)
        group3_layout.addWidget(btn6)
        group3.setLayout(group3_layout)
        layout.addWidget(group3)

        layout.addStretch()
        self.tabs.addTab(tab, "Annuités")

    def create_life_insurance_tab(self):
        """Crée l'onglet pour les assurances vie"""
        tab = QWidget()
        layout = QVBoxLayout()
        tab.setLayout(layout)

        # Groupe Assurance Vie Entière
        group = QGroupBox("Assurance Vie")
        group_layout = QVBoxLayout()

        h_layout1 = QHBoxLayout()
        h_layout1.addWidget(QLabel("Taux d'intérêt (i):"))
        self.life_ins_rate = QLineEdit("0.05")
        h_layout1.addWidget(self.life_ins_rate)

        group_layout.addLayout(h_layout1)

        h_layout2 = QHBoxLayout()
        h_layout2.addWidget(QLabel("Probabilités de décès qx (séparées par des virgules):"))
        group_layout.addLayout(h_layout2)

        self.qx_input = QLineEdit("0.001,0.002,0.003,0.004,0.005,0.006,0.007,0.008,0.009,0.010")
        group_layout.addWidget(self.qx_input)

        h_layout3 = QHBoxLayout()
        h_layout3.addWidget(QLabel("Durée (pour temporaire/mixte):"))
        self.insurance_term = QLineEdit("10")
        h_layout3.addWidget(self.insurance_term)
        group_layout.addLayout(h_layout3)

        btn1 = QPushButton("Prime Unique Vie Entière")
        btn1.clicked.connect(self.calc_whole_life_insurance)

        btn2 = QPushButton("Prime Unique Temporaire")
        btn2.clicked.connect(self.calc_term_life_insurance)

        btn3 = QPushButton("Prime Unique Mixte")
        btn3.clicked.connect(self.calc_endowment_insurance)

        group_layout.addWidget(btn1)
        group_layout.addWidget(btn2)
        group_layout.addWidget(btn3)

        group.setLayout(group_layout)
        layout.addWidget(group)

        layout.addStretch()
        self.tabs.addTab(tab, "Assurances Vie")

    def create_interest_rate_tab(self):
        """Crée l'onglet pour les taux d'intérêt"""
        tab = QWidget()
        layout = QVBoxLayout()
        tab.setLayout(layout)

        # Groupe conversion taux
        group = QGroupBox("Conversion de Taux")
        group_layout = QVBoxLayout()

        h_layout1 = QHBoxLayout()
        h_layout1.addWidget(QLabel("Taux nominal (r):"))
        self.nominal_rate = QLineEdit("0.06")
        h_layout1.addWidget(self.nominal_rate)
        h_layout1.addWidget(QLabel("Compositions par an (m):"))
        self.compounding_freq = QLineEdit("12")
        h_layout1.addWidget(self.compounding_freq)

        btn1 = QPushButton("Calculer Taux Effectif")
        btn1.clicked.connect(self.calc_effective_rate)

        group_layout.addLayout(h_layout1)
        group_layout.addWidget(btn1)

        h_layout2 = QHBoxLayout()
        h_layout2.addWidget(QLabel("Taux effectif (i):"))
        self.effective_rate = QLineEdit("0.05")
        h_layout2.addWidget(self.effective_rate)
        h_layout2.addWidget(QLabel("Compositions par an (m):"))
        self.compounding_freq2 = QLineEdit("12")
        h_layout2.addWidget(self.compounding_freq2)

        btn2 = QPushButton("Calculer Taux Nominal")
        btn2.clicked.connect(self.calc_nominal_rate)

        group_layout.addLayout(h_layout2)
        group_layout.addWidget(btn2)

        # Groupe facteur d'escompte
        group2 = QGroupBox("Facteur d'Escompte")
        group2_layout = QVBoxLayout()

        h_layout3 = QHBoxLayout()
        h_layout3.addWidget(QLabel("Taux d'intérêt (i):"))
        self.discount_rate = QLineEdit("0.05")
        h_layout3.addWidget(self.discount_rate)
        h_layout3.addWidget(QLabel("Nombre de périodes (n):"))
        self.discount_periods = QLineEdit("5")
        h_layout3.addWidget(self.discount_periods)

        btn3 = QPushButton("Calculer Facteur d'Escompte")
        btn3.clicked.connect(self.calc_discount_factor)

        group2_layout.addLayout(h_layout3)
        group2_layout.addWidget(btn3)

        group.setLayout(group_layout)
        group2.setLayout(group2_layout)
        layout.addWidget(group)
        layout.addWidget(group2)

        layout.addStretch()
        self.tabs.addTab(tab, "Taux d'Intérêt")

    def create_mortality_tab(self):
        """Crée l'onglet pour les calculs de mortalité"""
        tab = QWidget()
        layout = QVBoxLayout()
        tab.setLayout(layout)

        # Groupe taux de mortalité
        group = QGroupBox("Calculs de Mortalité")
        group_layout = QVBoxLayout()

        h_layout1 = QHBoxLayout()
        h_layout1.addWidget(QLabel("Nombre de décès (dx):"))
        self.dx_input = QLineEdit("100")
        h_layout1.addWidget(self.dx_input)
        h_layout1.addWidget(QLabel("Nombre de survivants (lx):"))
        self.lx_input = QLineEdit("10000")
        h_layout1.addWidget(self.lx_input)

        btn1 = QPushButton("Calculer Taux de Mortalité qx")
        btn1.clicked.connect(self.calc_mortality_rate)

        group_layout.addLayout(h_layout1)
        group_layout.addWidget(btn1)

        h_layout2 = QHBoxLayout()
        h_layout2.addWidget(QLabel("Taux de mortalité (qx):"))
        self.qx_single = QLineEdit("0.01")
        h_layout2.addWidget(self.qx_single)

        btn2 = QPushButton("Calculer Probabilité de Survie px")
        btn2.clicked.connect(self.calc_survival_probability)

        btn3 = QPushButton("Calculer Force de Mortalité μx")
        btn3.clicked.connect(self.calc_force_of_mortality)

        group_layout.addLayout(h_layout2)
        group_layout.addWidget(btn2)
        group_layout.addWidget(btn3)

        group.setLayout(group_layout)
        layout.addWidget(group)

        layout.addStretch()
        self.tabs.addTab(tab, "Mortalité")

    def create_results_area(self, main_layout):
        """Crée la zone d'affichage des résultats"""
        results_group = QGroupBox("Résultats")
        results_layout = QVBoxLayout()

        self.results_text = QTextEdit()
        self.results_text.setReadOnly(True)
        self.results_text.setMaximumHeight(200)
        results_layout.addWidget(self.results_text)

        clear_btn = QPushButton("Effacer les résultats")
        clear_btn.clicked.connect(self.clear_results)
        results_layout.addWidget(clear_btn)

        results_group.setLayout(results_layout)
        main_layout.addWidget(results_group)

    def add_result(self, text):
        """Ajoute un résultat à la zone de résultats"""
        current = self.results_text.toPlainText()
        if current:
            self.results_text.setPlainText(current + "\n" + text)
        else:
            self.results_text.setPlainText(text)

    def clear_results(self):
        """Efface la zone de résultats"""
        self.results_text.clear()

    def show_error(self, message):
        """Affiche un message d'erreur"""
        QMessageBox.critical(self, "Erreur", message)

    # Méthodes de calcul pour les annuités
    def calc_annuity_immediate_pv(self):
        """Calcule la valeur actuelle d'une annuité immédiate"""
        try:
            i = float(self.annuity_imm_rate.text())
            n = int(self.annuity_imm_periods.text())
            result = ActuarialFormulas.present_value_annuity_immediate(i, n)
            self.add_result(f"Valeur actuelle annuité immédiate (i={i}, n={n}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_annuity_immediate_fv(self):
        """Calcule la valeur future d'une annuité immédiate"""
        try:
            i = float(self.annuity_imm_rate.text())
            n = int(self.annuity_imm_periods.text())
            result = ActuarialFormulas.future_value_annuity_immediate(i, n)
            self.add_result(f"Valeur future annuité immédiate (i={i}, n={n}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_annuity_due_pv(self):
        """Calcule la valeur actuelle d'une annuité anticipée"""
        try:
            i = float(self.annuity_due_rate.text())
            n = int(self.annuity_due_periods.text())
            result = ActuarialFormulas.present_value_annuity_due(i, n)
            self.add_result(f"Valeur actuelle annuité anticipée (i={i}, n={n}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_annuity_due_fv(self):
        """Calcule la valeur future d'une annuité anticipée"""
        try:
            i = float(self.annuity_due_rate.text())
            n = int(self.annuity_due_periods.text())
            result = ActuarialFormulas.future_value_annuity_due(i, n)
            self.add_result(f"Valeur future annuité anticipée (i={i}, n={n}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_perpetuity_immediate(self):
        """Calcule la perpétuité immédiate"""
        try:
            i = float(self.perpetuity_rate.text())
            result = ActuarialFormulas.perpetuity_immediate(i)
            self.add_result(f"Perpétuité immédiate (i={i}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur: {str(e)}")

    def calc_perpetuity_due(self):
        """Calcule la perpétuité anticipée"""
        try:
            i = float(self.perpetuity_rate.text())
            result = ActuarialFormulas.perpetuity_due(i)
            self.add_result(f"Perpétuité anticipée (i={i}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur: {str(e)}")

    # Méthodes de calcul pour les assurances vie
    def calc_whole_life_insurance(self):
        """Calcule la prime unique pour une assurance vie entière"""
        try:
            i = float(self.life_ins_rate.text())
            qx_list = [float(x.strip()) for x in self.qx_input.text().split(',')]
            result = ActuarialFormulas.life_insurance_whole_life(qx_list, i)
            self.add_result(f"Prime unique vie entière (i={i}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_term_life_insurance(self):
        """Calcule la prime unique pour une assurance temporaire"""
        try:
            i = float(self.life_ins_rate.text())
            n = int(self.insurance_term.text())
            qx_list = [float(x.strip()) for x in self.qx_input.text().split(',')]
            result = ActuarialFormulas.life_insurance_term(qx_list, i, n)
            self.add_result(f"Prime unique temporaire {n} ans (i={i}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_endowment_insurance(self):
        """Calcule la prime unique pour une assurance mixte"""
        try:
            i = float(self.life_ins_rate.text())
            n = int(self.insurance_term.text())
            qx_list = [float(x.strip()) for x in self.qx_input.text().split(',')]
            result = ActuarialFormulas.endowment_insurance(qx_list, i, n)
            self.add_result(f"Prime unique mixte {n} ans (i={i}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    # Méthodes de calcul pour les taux d'intérêt
    def calc_effective_rate(self):
        """Calcule le taux effectif"""
        try:
            r = float(self.nominal_rate.text())
            m = int(self.compounding_freq.text())
            result = ActuarialFormulas.effective_rate_from_nominal(r, m)
            self.add_result(f"Taux effectif (r={r}, m={m}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_nominal_rate(self):
        """Calcule le taux nominal"""
        try:
            i = float(self.effective_rate.text())
            m = int(self.compounding_freq2.text())
            result = ActuarialFormulas.nominal_rate_from_effective(i, m)
            self.add_result(f"Taux nominal (i={i}, m={m}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_discount_factor(self):
        """Calcule le facteur d'escompte"""
        try:
            i = float(self.discount_rate.text())
            n = int(self.discount_periods.text())
            result = ActuarialFormulas.discount_factor(i, n)
            self.add_result(f"Facteur d'escompte (i={i}, n={n}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    # Méthodes de calcul pour la mortalité
    def calc_mortality_rate(self):
        """Calcule le taux de mortalité"""
        try:
            dx = float(self.dx_input.text())
            lx = float(self.lx_input.text())
            result = ActuarialFormulas.mortality_rate_qx(dx, lx)
            self.add_result(f"Taux de mortalité qx (dx={dx}, lx={lx}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_survival_probability(self):
        """Calcule la probabilité de survie"""
        try:
            qx = float(self.qx_single.text())
            result = ActuarialFormulas.survival_probability_px(qx)
            self.add_result(f"Probabilité de survie px (qx={qx}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_force_of_mortality(self):
        """Calcule la force de mortalité"""
        try:
            qx = float(self.qx_single.text())
            result = ActuarialFormulas.force_of_mortality(qx)
            self.add_result(f"Force de mortalité μx (qx={qx}): {result:.6f}")
        except ValueError as e:
            self.show_error(f"Erreur: {str(e)}")


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    window = fusionSheet()
    window.show()
    sys.exit(app.exec_())
