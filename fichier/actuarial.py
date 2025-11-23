# -*- coding: utf-8 -*-
"""
Module de formules actuarielles pour SheetPass
Actuarial formulas module for SheetPass

Ce module contient des formules actuarielles courantes pour:
- Annuités (immédiates et anticipées)
- Assurances vie
- Calculs de mortalité
- Fonctions de commutation
- Réserves mathématiques
- Obligations (prix, duration, convexité, rendements)
"""

import math


class ActuarialFormulas:
    """Classe contenant les formules actuarielles"""

    @staticmethod
    def present_value_annuity_immediate(i, n):
        """
        Valeur actuelle d'une annuité immédiate de 1 par période
        PV = a_n|i = (1 - v^n) / i

        Args:
            i (float): Taux d'intérêt par période
            n (int): Nombre de périodes

        Returns:
            float: Valeur actuelle de l'annuité
        """
        if i == 0:
            return n
        v = 1 / (1 + i)
        return (1 - v**n) / i

    @staticmethod
    def present_value_annuity_due(i, n):
        """
        Valeur actuelle d'une annuité anticipée de 1 par période
        PV = ä_n|i = (1 - v^n) / d

        Args:
            i (float): Taux d'intérêt par période
            n (int): Nombre de périodes

        Returns:
            float: Valeur actuelle de l'annuité anticipée
        """
        if i == 0:
            return n
        d = i / (1 + i)
        v = 1 / (1 + i)
        return (1 - v**n) / d

    @staticmethod
    def future_value_annuity_immediate(i, n):
        """
        Valeur future d'une annuité immédiate de 1 par période
        FV = s_n|i = ((1+i)^n - 1) / i

        Args:
            i (float): Taux d'intérêt par période
            n (int): Nombre de périodes

        Returns:
            float: Valeur future de l'annuité
        """
        if i == 0:
            return n
        return ((1 + i)**n - 1) / i

    @staticmethod
    def future_value_annuity_due(i, n):
        """
        Valeur future d'une annuité anticipée de 1 par période
        FV = s̈_n|i = ((1+i)^n - 1) / d

        Args:
            i (float): Taux d'intérêt par période
            n (int): Nombre de périodes

        Returns:
            float: Valeur future de l'annuité anticipée
        """
        if i == 0:
            return n
        d = i / (1 + i)
        return ((1 + i)**n - 1) / d

    @staticmethod
    def perpetuity_immediate(i):
        """
        Valeur actuelle d'une perpétuité immédiate
        PV = a_∞|i = 1/i

        Args:
            i (float): Taux d'intérêt par période

        Returns:
            float: Valeur actuelle de la perpétuité
        """
        if i == 0:
            raise ValueError("Le taux d'intérêt ne peut pas être 0 pour une perpétuité")
        return 1 / i

    @staticmethod
    def perpetuity_due(i):
        """
        Valeur actuelle d'une perpétuité anticipée
        PV = ä_∞|i = 1/d

        Args:
            i (float): Taux d'intérêt par période

        Returns:
            float: Valeur actuelle de la perpétuité anticipée
        """
        if i == 0:
            raise ValueError("Le taux d'intérêt ne peut pas être 0 pour une perpétuité")
        d = i / (1 + i)
        return 1 / d

    @staticmethod
    def discount_factor(i, n):
        """
        Facteur d'escompte
        v^n = 1/(1+i)^n

        Args:
            i (float): Taux d'intérêt par période
            n (int): Nombre de périodes

        Returns:
            float: Facteur d'escompte
        """
        return 1 / ((1 + i)**n)

    @staticmethod
    def effective_rate_from_nominal(r, m):
        """
        Taux effectif à partir d'un taux nominal composé m fois par an
        i = (1 + r/m)^m - 1

        Args:
            r (float): Taux nominal annuel
            m (int): Nombre de périodes de composition par an

        Returns:
            float: Taux effectif annuel
        """
        return (1 + r/m)**m - 1

    @staticmethod
    def nominal_rate_from_effective(i, m):
        """
        Taux nominal à partir d'un taux effectif
        r = m * ((1+i)^(1/m) - 1)

        Args:
            i (float): Taux effectif annuel
            m (int): Nombre de périodes de composition par an

        Returns:
            float: Taux nominal annuel
        """
        return m * ((1 + i)**(1/m) - 1)

    @staticmethod
    def life_insurance_whole_life(qx_list, i):
        """
        Prime unique nette pour une assurance vie entière
        A_x = Σ v^(k+1) * k|q_x

        Args:
            qx_list (list): Liste des probabilités de décès par âge
            i (float): Taux d'intérêt

        Returns:
            float: Prime unique nette
        """
        v = 1 / (1 + i)
        px = 1  # Probabilité de survie initiale
        a_value = 0

        for k, qx in enumerate(qx_list):
            a_value += v**(k+1) * px * qx
            px *= (1 - qx)

        return a_value

    @staticmethod
    def life_insurance_term(qx_list, i, n):
        """
        Prime unique nette pour une assurance temporaire de n ans
        A_x:n = Σ v^(k+1) * k|q_x pour k de 0 à n-1

        Args:
            qx_list (list): Liste des probabilités de décès par âge
            i (float): Taux d'intérêt
            n (int): Durée de la couverture

        Returns:
            float: Prime unique nette
        """
        v = 1 / (1 + i)
        px = 1
        a_value = 0

        for k in range(min(n, len(qx_list))):
            qx = qx_list[k]
            a_value += v**(k+1) * px * qx
            px *= (1 - qx)

        return a_value

    @staticmethod
    def endowment_insurance(qx_list, i, n):
        """
        Prime unique nette pour une assurance mixte
        A_x:n = A_x:n (temporaire) + v^n * n_p_x

        Args:
            qx_list (list): Liste des probabilités de décès par âge
            i (float): Taux d'intérêt
            n (int): Durée de la couverture

        Returns:
            float: Prime unique nette
        """
        # Composante décès
        term_insurance = ActuarialFormulas.life_insurance_term(qx_list, i, n)

        # Composante survie
        v = 1 / (1 + i)
        px = 1
        for k in range(min(n, len(qx_list))):
            px *= (1 - qx_list[k])

        survival_benefit = v**n * px

        return term_insurance + survival_benefit

    @staticmethod
    def life_annuity_immediate(px_list, i):
        """
        Valeur actuelle d'une rente viagère immédiate
        a_x = Σ v^k * k_p_x

        Args:
            px_list (list): Liste des probabilités de survie par période
            i (float): Taux d'intérêt

        Returns:
            float: Valeur actuelle de la rente viagère
        """
        v = 1 / (1 + i)
        cumul_px = 1
        annuity_value = 0

        for k, px in enumerate(px_list, start=1):
            cumul_px *= px
            annuity_value += v**k * cumul_px

        return annuity_value

    @staticmethod
    def life_annuity_due(px_list, i):
        """
        Valeur actuelle d'une rente viagère anticipée
        ä_x = Σ v^k * k_p_x

        Args:
            px_list (list): Liste des probabilités de survie par période
            i (float): Taux d'intérêt

        Returns:
            float: Valeur actuelle de la rente viagère anticipée
        """
        v = 1 / (1 + i)
        cumul_px = 1
        annuity_value = 1  # Premier paiement immédiat

        for k, px in enumerate(px_list, start=1):
            cumul_px *= px
            annuity_value += v**k * cumul_px

        return annuity_value

    @staticmethod
    def commutation_dx(lx, v):
        """
        Fonction de commutation D_x = v^x * l_x

        Args:
            lx (float): Nombre de survivants à l'âge x
            v (float): Facteur d'escompte annuel

        Returns:
            float: Valeur de D_x
        """
        return lx * v

    @staticmethod
    def commutation_nx(dx_list):
        """
        Fonction de commutation N_x = Σ D_t pour t de x à ω

        Args:
            dx_list (list): Liste des valeurs D_x de l'âge x à ω

        Returns:
            float: Valeur de N_x
        """
        return sum(dx_list)

    @staticmethod
    def commutation_cx(dx, dx_plus_1):
        """
        Fonction de commutation C_x = D_x - D_(x+1)

        Args:
            dx (float): Valeur de D_x
            dx_plus_1 (float): Valeur de D_(x+1)

        Returns:
            float: Valeur de C_x
        """
        return dx - dx_plus_1

    @staticmethod
    def commutation_mx(cx_list):
        """
        Fonction de commutation M_x = Σ C_t pour t de x à ω

        Args:
            cx_list (list): Liste des valeurs C_x de l'âge x à ω

        Returns:
            float: Valeur de M_x
        """
        return sum(cx_list)

    @staticmethod
    def premium_annual_whole_life(ax, ax_annuity):
        """
        Prime annuelle pour une assurance vie entière
        P = A_x / ä_x

        Args:
            ax (float): Valeur de A_x (prime unique)
            ax_annuity (float): Valeur de ä_x (rente viagère anticipée)

        Returns:
            float: Prime annuelle
        """
        if ax_annuity == 0:
            raise ValueError("La valeur de la rente ne peut pas être 0")
        return ax / ax_annuity

    @staticmethod
    def reserve_prospective(future_benefits, future_premiums):
        """
        Réserve mathématique prospective
        V = VA(prestations futures) - VA(primes futures)

        Args:
            future_benefits (float): Valeur actuelle des prestations futures
            future_premiums (float): Valeur actuelle des primes futures

        Returns:
            float: Réserve mathématique
        """
        return future_benefits - future_premiums

    @staticmethod
    def mortality_rate_qx(dx, lx):
        """
        Taux de mortalité q_x = d_x / l_x

        Args:
            dx (float): Nombre de décès entre x et x+1
            lx (float): Nombre de survivants à l'âge x

        Returns:
            float: Taux de mortalité
        """
        if lx == 0:
            return 0
        return dx / lx

    @staticmethod
    def survival_probability_px(qx):
        """
        Probabilité de survie p_x = 1 - q_x

        Args:
            qx (float): Taux de mortalité

        Returns:
            float: Probabilité de survie
        """
        return 1 - qx

    @staticmethod
    def deferred_life_annuity(px_list, i, n):
        """
        Rente viagère différée de n années
        n|ä_x = v^n * n_p_x * ä_(x+n)

        Args:
            px_list (list): Liste des probabilités de survie
            i (float): Taux d'intérêt
            n (int): Période de différé

        Returns:
            float: Valeur actuelle de la rente différée
        """
        v = 1 / (1 + i)

        # Probabilité de survie pour n années
        n_px = 1
        for k in range(n):
            if k < len(px_list):
                n_px *= px_list[k]

        # Rente viagère à partir de x+n
        annuity_value = ActuarialFormulas.life_annuity_due(px_list[n:], i) if n < len(px_list) else 0

        return v**n * n_px * annuity_value

    @staticmethod
    def force_of_mortality(qx):
        """
        Force de mortalité (approximation)
        μ_x ≈ -ln(1 - q_x)

        Args:
            qx (float): Taux de mortalité

        Returns:
            float: Force de mortalité
        """
        if qx >= 1:
            raise ValueError("Le taux de mortalité doit être inférieur à 1")
        return -math.log(1 - qx)

    # ============ FORMULES D'OBLIGATIONS ============

    @staticmethod
    def bond_price_coupon(face_value, coupon_rate, ytm, periods):
        """
        Prix d'une obligation avec coupons
        P = C * a_n|i + F * v^n

        Args:
            face_value (float): Valeur nominale de l'obligation
            coupon_rate (float): Taux du coupon (annuel)
            ytm (float): Rendement actuariel (yield to maturity)
            periods (int): Nombre de périodes jusqu'à l'échéance

        Returns:
            float: Prix de l'obligation
        """
        if ytm == 0:
            return face_value + (coupon_rate * face_value * periods)

        coupon = face_value * coupon_rate
        v = 1 / (1 + ytm)

        # Valeur actuelle des coupons
        pv_coupons = coupon * ActuarialFormulas.present_value_annuity_immediate(ytm, periods)

        # Valeur actuelle de la valeur nominale
        pv_face = face_value * v**periods

        return pv_coupons + pv_face

    @staticmethod
    def bond_price_zero_coupon(face_value, ytm, periods):
        """
        Prix d'une obligation à coupon zéro
        P = F * v^n

        Args:
            face_value (float): Valeur nominale de l'obligation
            ytm (float): Rendement actuariel
            periods (int): Nombre de périodes jusqu'à l'échéance

        Returns:
            float: Prix de l'obligation
        """
        v = 1 / (1 + ytm)
        return face_value * v**periods

    @staticmethod
    def bond_yield_to_maturity_approx(price, face_value, coupon_rate, years):
        """
        Approximation du rendement actuariel (yield to maturity)
        YTM ≈ [C + (F - P)/n] / [(F + P)/2]

        Args:
            price (float): Prix actuel de l'obligation
            face_value (float): Valeur nominale
            coupon_rate (float): Taux du coupon annuel
            years (int): Nombre d'années jusqu'à l'échéance

        Returns:
            float: Rendement actuariel approximatif
        """
        if price == 0 or years == 0:
            raise ValueError("Le prix et le nombre d'années doivent être > 0")

        coupon = face_value * coupon_rate
        numerator = coupon + (face_value - price) / years
        denominator = (face_value + price) / 2

        return numerator / denominator

    @staticmethod
    def bond_macaulay_duration(face_value, coupon_rate, ytm, periods):
        """
        Duration de Macaulay
        D_Mac = Σ(t * PV(CF_t)) / P

        Args:
            face_value (float): Valeur nominale de l'obligation
            coupon_rate (float): Taux du coupon
            ytm (float): Rendement actuariel
            periods (int): Nombre de périodes

        Returns:
            float: Duration de Macaulay
        """
        coupon = face_value * coupon_rate
        v = 1 / (1 + ytm)

        # Calcul de la somme pondérée des flux
        weighted_pv = 0
        for t in range(1, periods + 1):
            if t < periods:
                cash_flow = coupon
            else:
                cash_flow = coupon + face_value

            weighted_pv += t * cash_flow * v**t

        # Prix de l'obligation
        bond_price = ActuarialFormulas.bond_price_coupon(face_value, coupon_rate, ytm, periods)

        if bond_price == 0:
            return 0

        return weighted_pv / bond_price

    @staticmethod
    def bond_modified_duration(macaulay_duration, ytm, frequency=1):
        """
        Duration modifiée
        D_Mod = D_Mac / (1 + ytm/m)

        Args:
            macaulay_duration (float): Duration de Macaulay
            ytm (float): Rendement actuariel
            frequency (int): Fréquence des paiements par an (défaut: 1)

        Returns:
            float: Duration modifiée
        """
        return macaulay_duration / (1 + ytm / frequency)

    @staticmethod
    def bond_convexity(face_value, coupon_rate, ytm, periods):
        """
        Convexité d'une obligation
        Convexity = Σ[t(t+1) * PV(CF_t)] / [P * (1+ytm)^2]

        Args:
            face_value (float): Valeur nominale de l'obligation
            coupon_rate (float): Taux du coupon
            ytm (float): Rendement actuariel
            periods (int): Nombre de périodes

        Returns:
            float: Convexité
        """
        coupon = face_value * coupon_rate
        v = 1 / (1 + ytm)

        # Calcul de la somme pondérée
        weighted_pv = 0
        for t in range(1, periods + 1):
            if t < periods:
                cash_flow = coupon
            else:
                cash_flow = coupon + face_value

            weighted_pv += t * (t + 1) * cash_flow * v**t

        # Prix de l'obligation
        bond_price = ActuarialFormulas.bond_price_coupon(face_value, coupon_rate, ytm, periods)

        if bond_price == 0:
            return 0

        return weighted_pv / (bond_price * (1 + ytm)**2)

    @staticmethod
    def bond_price_change_duration(price, modified_duration, yield_change):
        """
        Variation de prix approximative basée sur la duration
        ΔP ≈ -D_Mod * Δy * P

        Args:
            price (float): Prix actuel de l'obligation
            modified_duration (float): Duration modifiée
            yield_change (float): Variation du rendement (en points)

        Returns:
            float: Variation approximative du prix
        """
        return -modified_duration * yield_change * price

    @staticmethod
    def bond_price_change_convexity(price, modified_duration, convexity, yield_change):
        """
        Variation de prix avec ajustement de convexité
        ΔP ≈ -D_Mod * Δy * P + 0.5 * C * (Δy)^2 * P

        Args:
            price (float): Prix actuel de l'obligation
            modified_duration (float): Duration modifiée
            convexity (float): Convexité
            yield_change (float): Variation du rendement

        Returns:
            float: Variation approximative du prix avec convexité
        """
        duration_effect = -modified_duration * yield_change * price
        convexity_effect = 0.5 * convexity * (yield_change**2) * price

        return duration_effect + convexity_effect

    @staticmethod
    def bond_current_yield(coupon_payment, market_price):
        """
        Rendement courant (current yield)
        Current Yield = Coupon annuel / Prix du marché

        Args:
            coupon_payment (float): Paiement annuel du coupon
            market_price (float): Prix de marché actuel

        Returns:
            float: Rendement courant
        """
        if market_price == 0:
            raise ValueError("Le prix de marché ne peut pas être 0")
        return coupon_payment / market_price

    @staticmethod
    def bond_accrued_interest(face_value, coupon_rate, days_since_last, days_in_period):
        """
        Intérêts courus
        AI = (F * c * jours_écoulés) / jours_période

        Args:
            face_value (float): Valeur nominale
            coupon_rate (float): Taux du coupon annuel
            days_since_last (int): Jours depuis le dernier paiement
            days_in_period (int): Jours dans la période de coupon

        Returns:
            float: Intérêts courus
        """
        if days_in_period == 0:
            raise ValueError("Le nombre de jours dans la période doit être > 0")

        annual_coupon = face_value * coupon_rate
        return (annual_coupon * days_since_last) / days_in_period

    @staticmethod
    def bond_dirty_price(clean_price, accrued_interest):
        """
        Prix sale (dirty price) = Prix propre + Intérêts courus

        Args:
            clean_price (float): Prix propre (clean price)
            accrued_interest (float): Intérêts courus

        Returns:
            float: Prix sale
        """
        return clean_price + accrued_interest

    @staticmethod
    def bond_clean_price(dirty_price, accrued_interest):
        """
        Prix propre (clean price) = Prix sale - Intérêts courus

        Args:
            dirty_price (float): Prix sale (dirty price)
            accrued_interest (float): Intérêts courus

        Returns:
            float: Prix propre
        """
        return dirty_price - accrued_interest

    @staticmethod
    def bond_spot_rate_from_ytm(ytm, periods):
        """
        Taux spot à partir du YTM pour une obligation à coupon zéro
        Spot Rate = [(F/P)^(1/n)] - 1

        Args:
            ytm (float): Rendement actuariel
            periods (int): Nombre de périodes

        Returns:
            float: Taux spot
        """
        # Pour une obligation à coupon zéro, le spot rate = YTM
        return ytm

    @staticmethod
    def bond_forward_rate(spot_1, periods_1, spot_2, periods_2):
        """
        Taux forward implicite
        (1 + s_2)^t2 = (1 + s_1)^t1 * (1 + f)^(t2-t1)

        Args:
            spot_1 (float): Taux spot pour la période t1
            periods_1 (int): Nombre de périodes t1
            spot_2 (float): Taux spot pour la période t2
            periods_2 (int): Nombre de périodes t2

        Returns:
            float: Taux forward
        """
        if periods_2 <= periods_1:
            raise ValueError("periods_2 doit être supérieur à periods_1")

        numerator = (1 + spot_2)**periods_2
        denominator = (1 + spot_1)**periods_1
        periods_diff = periods_2 - periods_1

        return (numerator / denominator)**(1/periods_diff) - 1


# Fonctions helper pour les calculs rapides
def annuite_immediate(taux, periodes):
    """Calcul rapide d'une annuité immédiate"""
    return ActuarialFormulas.present_value_annuity_immediate(taux, periodes)


def annuite_anticipee(taux, periodes):
    """Calcul rapide d'une annuité anticipée"""
    return ActuarialFormulas.present_value_annuity_due(taux, periodes)


def valeur_future_annuite(taux, periodes):
    """Calcul rapide de la valeur future d'une annuité"""
    return ActuarialFormulas.future_value_annuity_immediate(taux, periodes)


def taux_effectif(taux_nominal, compositions_par_an):
    """Calcul rapide du taux effectif"""
    return ActuarialFormulas.effective_rate_from_nominal(taux_nominal, compositions_par_an)


if __name__ == "__main__":
    # Tests des formules
    print("=== Tests des formules actuarielles ===\n")

    # Test annuité immédiate
    i = 0.05
    n = 10
    pv_annuity = ActuarialFormulas.present_value_annuity_immediate(i, n)
    print(f"Valeur actuelle annuité immédiate (i={i}, n={n}): {pv_annuity:.4f}")

    # Test annuité anticipée
    pv_annuity_due = ActuarialFormulas.present_value_annuity_due(i, n)
    print(f"Valeur actuelle annuité anticipée (i={i}, n={n}): {pv_annuity_due:.4f}")

    # Test valeur future
    fv_annuity = ActuarialFormulas.future_value_annuity_immediate(i, n)
    print(f"Valeur future annuité (i={i}, n={n}): {fv_annuity:.4f}")

    # Test perpétuité
    perpetuity = ActuarialFormulas.perpetuity_immediate(i)
    print(f"Perpétuité immédiate (i={i}): {perpetuity:.4f}")

    # Test taux effectif
    r = 0.06
    m = 12
    i_eff = ActuarialFormulas.effective_rate_from_nominal(r, m)
    print(f"Taux effectif (r={r}, m={m}): {i_eff:.6f}")

    # Test assurance vie
    qx_list = [0.001, 0.002, 0.003, 0.004, 0.005]
    whole_life = ActuarialFormulas.life_insurance_whole_life(qx_list, i)
    print(f"\nPrime unique vie entière: {whole_life:.6f}")

    term_life = ActuarialFormulas.life_insurance_term(qx_list, i, 3)
    print(f"Prime unique temporaire (3 ans): {term_life:.6f}")

    # Test obligations
    print("\n=== Tests des formules d'obligations ===\n")

    face_value = 1000
    coupon_rate = 0.06
    ytm = 0.05
    periods = 10

    # Prix obligation avec coupons
    bond_price = ActuarialFormulas.bond_price_coupon(face_value, coupon_rate, ytm, periods)
    print(f"Prix obligation (VN={face_value}, c={coupon_rate}, ytm={ytm}, n={periods}): {bond_price:.2f}")

    # Prix obligation zéro coupon
    zero_bond = ActuarialFormulas.bond_price_zero_coupon(face_value, ytm, periods)
    print(f"Prix obligation zéro coupon: {zero_bond:.2f}")

    # Duration de Macaulay
    mac_dur = ActuarialFormulas.bond_macaulay_duration(face_value, coupon_rate, ytm, periods)
    print(f"Duration de Macaulay: {mac_dur:.4f}")

    # Duration modifiée
    mod_dur = ActuarialFormulas.bond_modified_duration(mac_dur, ytm)
    print(f"Duration modifiée: {mod_dur:.4f}")

    # Convexité
    convexity = ActuarialFormulas.bond_convexity(face_value, coupon_rate, ytm, periods)
    print(f"Convexité: {convexity:.4f}")

    # Rendement courant
    current_yield = ActuarialFormulas.bond_current_yield(face_value * coupon_rate, bond_price)
    print(f"Rendement courant: {current_yield:.4f}")

    # Variation de prix avec duration
    yield_change = 0.01  # Augmentation de 1%
    price_change = ActuarialFormulas.bond_price_change_duration(bond_price, mod_dur, yield_change)
    print(f"\nVariation de prix (Δy=+1%): {price_change:.2f}")

    # Variation de prix avec convexité
    price_change_conv = ActuarialFormulas.bond_price_change_convexity(bond_price, mod_dur, convexity, yield_change)
    print(f"Variation de prix avec convexité: {price_change_conv:.2f}")
