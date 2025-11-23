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

        # Onglet Obligations
        self.create_bonds_tab()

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

    def create_bonds_tab(self):
        """Crée l'onglet pour les calculs d'obligations"""
        tab = QWidget()
        layout = QVBoxLayout()
        tab.setLayout(layout)

        # Groupe Prix des Obligations
        group1 = QGroupBox("Prix des Obligations")
        group1_layout = QVBoxLayout()

        h_layout1 = QHBoxLayout()
        h_layout1.addWidget(QLabel("Valeur nominale (F):"))
        self.bond_face_value = QLineEdit("1000")
        h_layout1.addWidget(self.bond_face_value)
        h_layout1.addWidget(QLabel("Taux coupon (c):"))
        self.bond_coupon_rate = QLineEdit("0.06")
        h_layout1.addWidget(self.bond_coupon_rate)

        h_layout2 = QHBoxLayout()
        h_layout2.addWidget(QLabel("YTM (rendement):"))
        self.bond_ytm = QLineEdit("0.05")
        h_layout2.addWidget(self.bond_ytm)
        h_layout2.addWidget(QLabel("Périodes (n):"))
        self.bond_periods = QLineEdit("10")
        h_layout2.addWidget(self.bond_periods)

        btn1 = QPushButton("Calculer Prix Obligation avec Coupons")
        btn1.clicked.connect(self.calc_bond_price_coupon)

        btn2 = QPushButton("Calculer Prix Obligation Zéro Coupon")
        btn2.clicked.connect(self.calc_bond_price_zero)

        btn3 = QPushButton("Calculer YTM Approximatif")
        btn3.clicked.connect(self.calc_ytm_approx)

        group1_layout.addLayout(h_layout1)
        group1_layout.addLayout(h_layout2)
        group1_layout.addWidget(btn1)
        group1_layout.addWidget(btn2)
        group1_layout.addWidget(btn3)
        group1.setLayout(group1_layout)
        layout.addWidget(group1)

        # Groupe Duration et Convexité
        group2 = QGroupBox("Duration et Convexité")
        group2_layout = QVBoxLayout()

        h_layout3 = QHBoxLayout()
        h_layout3.addWidget(QLabel("Valeur nominale (F):"))
        self.bond_face_value2 = QLineEdit("1000")
        h_layout3.addWidget(self.bond_face_value2)
        h_layout3.addWidget(QLabel("Taux coupon (c):"))
        self.bond_coupon_rate2 = QLineEdit("0.06")
        h_layout3.addWidget(self.bond_coupon_rate2)

        h_layout4 = QHBoxLayout()
        h_layout4.addWidget(QLabel("YTM:"))
        self.bond_ytm2 = QLineEdit("0.05")
        h_layout4.addWidget(self.bond_ytm2)
        h_layout4.addWidget(QLabel("Périodes (n):"))
        self.bond_periods2 = QLineEdit("10")
        h_layout4.addWidget(self.bond_periods2)

        btn4 = QPushButton("Calculer Duration de Macaulay")
        btn4.clicked.connect(self.calc_macaulay_duration)

        btn5 = QPushButton("Calculer Duration Modifiée")
        btn5.clicked.connect(self.calc_modified_duration)

        btn6 = QPushButton("Calculer Convexité")
        btn6.clicked.connect(self.calc_convexity)

        group2_layout.addLayout(h_layout3)
        group2_layout.addLayout(h_layout4)
        group2_layout.addWidget(btn4)
        group2_layout.addWidget(btn5)
        group2_layout.addWidget(btn6)
        group2.setLayout(group2_layout)
        layout.addWidget(group2)

        # Groupe Sensibilité au Prix
        group3 = QGroupBox("Sensibilité au Prix")
        group3_layout = QVBoxLayout()

        h_layout5 = QHBoxLayout()
        h_layout5.addWidget(QLabel("Prix actuel:"))
        self.bond_current_price = QLineEdit("1077.22")
        h_layout5.addWidget(self.bond_current_price)
        h_layout5.addWidget(QLabel("Duration modifiée:"))
        self.bond_mod_dur = QLineEdit("7.52")
        h_layout5.addWidget(self.bond_mod_dur)

        h_layout6 = QHBoxLayout()
        h_layout6.addWidget(QLabel("Convexité:"))
        self.bond_convex = QLineEdit("72.17")
        h_layout6.addWidget(self.bond_convex)
        h_layout6.addWidget(QLabel("Δ Rendement (Δy):"))
        self.bond_yield_change = QLineEdit("0.01")
        h_layout6.addWidget(self.bond_yield_change)

        btn7 = QPushButton("Variation Prix (Duration seule)")
        btn7.clicked.connect(self.calc_price_change_duration)

        btn8 = QPushButton("Variation Prix (Duration + Convexité)")
        btn8.clicked.connect(self.calc_price_change_convexity)

        group3_layout.addLayout(h_layout5)
        group3_layout.addLayout(h_layout6)
        group3_layout.addWidget(btn7)
        group3_layout.addWidget(btn8)
        group3.setLayout(group3_layout)
        layout.addWidget(group3)

        # Groupe Rendements et Intérêts Courus
        group4 = QGroupBox("Rendements et Intérêts Courus")
        group4_layout = QVBoxLayout()

        h_layout7 = QHBoxLayout()
        h_layout7.addWidget(QLabel("Coupon annuel:"))
        self.bond_annual_coupon = QLineEdit("60")
        h_layout7.addWidget(self.bond_annual_coupon)
        h_layout7.addWidget(QLabel("Prix de marché:"))
        self.bond_market_price = QLineEdit("1077.22")
        h_layout7.addWidget(self.bond_market_price)

        btn9 = QPushButton("Calculer Rendement Courant")
        btn9.clicked.connect(self.calc_current_yield)

        h_layout8 = QHBoxLayout()
        h_layout8.addWidget(QLabel("VN:"))
        self.bond_face_ai = QLineEdit("1000")
        h_layout8.addWidget(self.bond_face_ai)
        h_layout8.addWidget(QLabel("Taux coupon:"))
        self.bond_coupon_ai = QLineEdit("0.06")
        h_layout8.addWidget(self.bond_coupon_ai)

        h_layout9 = QHBoxLayout()
        h_layout9.addWidget(QLabel("Jours écoulés:"))
        self.bond_days_since = QLineEdit("45")
        h_layout9.addWidget(self.bond_days_since)
        h_layout9.addWidget(QLabel("Jours période:"))
        self.bond_days_period = QLineEdit("180")
        h_layout9.addWidget(self.bond_days_period)

        btn10 = QPushButton("Calculer Intérêts Courus")
        btn10.clicked.connect(self.calc_accrued_interest)

        group4_layout.addLayout(h_layout7)
        group4_layout.addWidget(btn9)
        group4_layout.addLayout(h_layout8)
        group4_layout.addLayout(h_layout9)
        group4_layout.addWidget(btn10)
        group4.setLayout(group4_layout)
        layout.addWidget(group4)

        layout.addStretch()
        self.tabs.addTab(tab, "Obligations")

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

    # Méthodes de calcul pour les obligations
    def calc_bond_price_coupon(self):
        """Calcule le prix d'une obligation avec coupons"""
        try:
            face = float(self.bond_face_value.text())
            coupon = float(self.bond_coupon_rate.text())
            ytm = float(self.bond_ytm.text())
            periods = int(self.bond_periods.text())
            result = ActuarialFormulas.bond_price_coupon(face, coupon, ytm, periods)
            self.add_result(f"Prix obligation avec coupons (F={face}, c={coupon}, ytm={ytm}, n={periods}): {result:.2f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_bond_price_zero(self):
        """Calcule le prix d'une obligation zéro coupon"""
        try:
            face = float(self.bond_face_value.text())
            ytm = float(self.bond_ytm.text())
            periods = int(self.bond_periods.text())
            result = ActuarialFormulas.bond_price_zero_coupon(face, ytm, periods)
            self.add_result(f"Prix obligation zéro coupon (F={face}, ytm={ytm}, n={periods}): {result:.2f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_ytm_approx(self):
        """Calcule le YTM approximatif"""
        try:
            # Calculer d'abord le prix pour avoir un prix de référence
            face = float(self.bond_face_value.text())
            coupon = float(self.bond_coupon_rate.text())
            ytm = float(self.bond_ytm.text())
            periods = int(self.bond_periods.text())

            # Calculer le prix actuel
            price = ActuarialFormulas.bond_price_coupon(face, coupon, ytm, periods)

            # Calculer YTM approximatif à partir du prix
            ytm_approx = ActuarialFormulas.bond_yield_to_maturity_approx(price, face, coupon, periods)
            self.add_result(f"YTM approximatif (Prix={price:.2f}): {ytm_approx:.4f} ({ytm_approx*100:.2f}%)")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_macaulay_duration(self):
        """Calcule la duration de Macaulay"""
        try:
            face = float(self.bond_face_value2.text())
            coupon = float(self.bond_coupon_rate2.text())
            ytm = float(self.bond_ytm2.text())
            periods = int(self.bond_periods2.text())
            result = ActuarialFormulas.bond_macaulay_duration(face, coupon, ytm, periods)
            self.add_result(f"Duration de Macaulay: {result:.4f} périodes")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_modified_duration(self):
        """Calcule la duration modifiée"""
        try:
            face = float(self.bond_face_value2.text())
            coupon = float(self.bond_coupon_rate2.text())
            ytm = float(self.bond_ytm2.text())
            periods = int(self.bond_periods2.text())

            mac_dur = ActuarialFormulas.bond_macaulay_duration(face, coupon, ytm, periods)
            mod_dur = ActuarialFormulas.bond_modified_duration(mac_dur, ytm)
            self.add_result(f"Duration modifiée: {mod_dur:.4f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_convexity(self):
        """Calcule la convexité"""
        try:
            face = float(self.bond_face_value2.text())
            coupon = float(self.bond_coupon_rate2.text())
            ytm = float(self.bond_ytm2.text())
            periods = int(self.bond_periods2.text())
            result = ActuarialFormulas.bond_convexity(face, coupon, ytm, periods)
            self.add_result(f"Convexité: {result:.4f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_price_change_duration(self):
        """Calcule la variation de prix avec duration"""
        try:
            price = float(self.bond_current_price.text())
            mod_dur = float(self.bond_mod_dur.text())
            yield_change = float(self.bond_yield_change.text())

            result = ActuarialFormulas.bond_price_change_duration(price, mod_dur, yield_change)
            new_price = price + result
            self.add_result(f"Variation de prix (duration): {result:.2f}")
            self.add_result(f"Nouveau prix estimé: {new_price:.2f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_price_change_convexity(self):
        """Calcule la variation de prix avec duration et convexité"""
        try:
            price = float(self.bond_current_price.text())
            mod_dur = float(self.bond_mod_dur.text())
            convexity = float(self.bond_convex.text())
            yield_change = float(self.bond_yield_change.text())

            result = ActuarialFormulas.bond_price_change_convexity(price, mod_dur, convexity, yield_change)
            new_price = price + result
            self.add_result(f"Variation de prix (duration + convexité): {result:.2f}")
            self.add_result(f"Nouveau prix estimé: {new_price:.2f}")
        except ValueError as e:
            self.show_error(f"Erreur de saisie: {str(e)}")

    def calc_current_yield(self):
        """Calcule le rendement courant"""
        try:
            coupon = float(self.bond_annual_coupon.text())
            price = float(self.bond_market_price.text())
            result = ActuarialFormulas.bond_current_yield(coupon, price)
            self.add_result(f"Rendement courant: {result:.4f} ({result*100:.2f}%)")
        except ValueError as e:
            self.show_error(f"Erreur: {str(e)}")

    def calc_accrued_interest(self):
        """Calcule les intérêts courus"""
        try:
            face = float(self.bond_face_ai.text())
            coupon = float(self.bond_coupon_ai.text())
            days_since = int(self.bond_days_since.text())
            days_period = int(self.bond_days_period.text())

            result = ActuarialFormulas.bond_accrued_interest(face, coupon, days_since, days_period)
            self.add_result(f"Intérêts courus ({days_since}/{days_period} jours): {result:.2f}")
        except ValueError as e:
            self.show_error(f"Erreur: {str(e)}")


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    window = fusionSheet()
    window.show()
    sys.exit(app.exec_())
