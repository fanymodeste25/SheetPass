# Formules Actuarielles - SheetPass

## Description

Ce module contient une bibliothèque complète de formules actuarielles couramment utilisées dans les calculs d'assurance et de finance. L'application PyQt5 fournit une interface utilisateur graphique pour effectuer ces calculs de manière interactive.

## Formules Implémentées

### 1. Annuités

#### Annuité Immédiate
- **Valeur actuelle**: `a_n|i = (1 - v^n) / i`
- **Valeur future**: `s_n|i = ((1+i)^n - 1) / i`

#### Annuité Anticipée
- **Valeur actuelle**: `ä_n|i = (1 - v^n) / d`
- **Valeur future**: `s̈_n|i = ((1+i)^n - 1) / d`

#### Perpétuités
- **Perpétuité immédiate**: `a_∞|i = 1/i`
- **Perpétuité anticipée**: `ä_∞|i = 1/d`

### 2. Taux d'Intérêt

#### Conversions
- **Taux effectif à partir du nominal**: `i = (1 + r/m)^m - 1`
- **Taux nominal à partir de l'effectif**: `r = m * ((1+i)^(1/m) - 1)`
- **Facteur d'escompte**: `v^n = 1/(1+i)^n`

### 3. Assurances Vie

#### Types d'Assurance
- **Vie entière**: `A_x = Σ v^(k+1) * k|q_x`
- **Temporaire n années**: `A_x:n = Σ v^(k+1) * k|q_x` (pour k de 0 à n-1)
- **Assurance mixte**: `A_x:n = A_x:n (temporaire) + v^n * n_p_x`

#### Rentes Viagères
- **Rente viagère immédiate**: `a_x = Σ v^k * k_p_x`
- **Rente viagère anticipée**: `ä_x = Σ v^k * k_p_x`
- **Rente viagère différée**: `n|ä_x = v^n * n_p_x * ä_(x+n)`

### 4. Mortalité

#### Calculs de Base
- **Taux de mortalité**: `q_x = d_x / l_x`
- **Probabilité de survie**: `p_x = 1 - q_x`
- **Force de mortalité**: `μ_x ≈ -ln(1 - q_x)`

### 5. Fonctions de Commutation

- **D_x**: `D_x = v^x * l_x`
- **N_x**: `N_x = Σ D_t` (de x à ω)
- **C_x**: `C_x = D_x - D_(x+1)`
- **M_x**: `M_x = Σ C_t` (de x à ω)

### 6. Primes et Réserves

- **Prime annuelle vie entière**: `P = A_x / ä_x`
- **Réserve prospective**: `V = VA(prestations futures) - VA(primes futures)`

### 7. Obligations (Bonds)

#### Prix des Obligations
- **Obligation avec coupons**: `P = C * a_n|i + F * v^n`
  - C = Paiement du coupon
  - F = Valeur nominale
  - n = Nombre de périodes
- **Obligation zéro coupon**: `P = F * v^n`
- **YTM approximatif**: `YTM ≈ [C + (F - P)/n] / [(F + P)/2]`

#### Duration et Sensibilité
- **Duration de Macaulay**: `D_Mac = Σ(t * PV(CF_t)) / P`
  - Mesure la durée de vie moyenne pondérée des flux de trésorerie
- **Duration modifiée**: `D_Mod = D_Mac / (1 + ytm/m)`
  - Mesure la sensibilité du prix aux variations de taux
- **Convexité**: `Convexity = Σ[t(t+1) * PV(CF_t)] / [P * (1+ytm)²]`
  - Mesure la courbure de la relation prix-rendement

#### Variation de Prix
- **Avec duration seule**: `ΔP ≈ -D_Mod * Δy * P`
- **Avec convexité**: `ΔP ≈ -D_Mod * Δy * P + 0.5 * C * (Δy)² * P`

#### Rendements
- **Rendement courant**: `Current Yield = Coupon annuel / Prix de marché`
- **Intérêts courus**: `AI = (F * c * jours_écoulés) / jours_période`
- **Prix sale (dirty price)**: `Prix sale = Prix propre + Intérêts courus`
- **Prix propre (clean price)**: `Prix propre = Prix sale - Intérêts courus`

#### Taux Forward
- **Taux forward implicite**: `(1 + s_2)^t2 = (1 + s_1)^t1 * (1 + f)^(t2-t1)`

## Utilisation

### En ligne de commande (module Python)

```python
from fichier.actuarial import ActuarialFormulas

# Calcul d'une annuité immédiate
pv = ActuarialFormulas.present_value_annuity_immediate(i=0.05, n=10)
print(f"Valeur actuelle: {pv}")

# Calcul d'une assurance vie entière
qx_list = [0.001, 0.002, 0.003, 0.004, 0.005]
insurance = ActuarialFormulas.life_insurance_whole_life(qx_list, i=0.05)
print(f"Prime unique: {insurance}")

# Calcul du taux effectif
i_eff = ActuarialFormulas.effective_rate_from_nominal(r=0.06, m=12)
print(f"Taux effectif: {i_eff}")
```

### Interface graphique (PyQt5)

Lancer l'application:

```bash
python main.py
```

L'interface comprend 5 onglets:
1. **Annuités**: Calculs d'annuités immédiates, anticipées et perpétuités
2. **Assurances Vie**: Primes uniques pour vie entière, temporaire et mixte
3. **Taux d'Intérêt**: Conversions de taux et facteurs d'escompte
4. **Mortalité**: Calculs de taux de mortalité et probabilités de survie
5. **Obligations**: Prix, duration, convexité, rendements et intérêts courus

## Exemples de Calculs

### Exemple 1: Rente de retraite
Un individu souhaite recevoir 1 000€ par mois pendant 20 ans. Avec un taux d'intérêt de 4% par an:

```python
# Taux mensuel
i_mensuel = 0.04 / 12
n = 20 * 12  # 240 mois

pv = ActuarialFormulas.present_value_annuity_immediate(i_mensuel, n)
capital_necessaire = 1000 * pv
print(f"Capital nécessaire: {capital_necessaire:.2f}€")
```

### Exemple 2: Assurance vie
Prime unique pour une assurance temporaire de 10 ans avec un capital de 100 000€:

```python
# Table de mortalité simplifiée
qx_list = [0.001] * 10
i = 0.03

prime_unitaire = ActuarialFormulas.life_insurance_term(qx_list, i, 10)
prime_totale = 100000 * prime_unitaire
print(f"Prime unique: {prime_totale:.2f}€")
```

### Exemple 3: Conversion de taux
Taux nominal de 6% composé mensuellement:

```python
i_eff = ActuarialFormulas.effective_rate_from_nominal(0.06, 12)
print(f"Taux effectif annuel: {i_eff*100:.4f}%")
# Résultat: 6.1678%
```

### Exemple 4: Valorisation d'une obligation
Une obligation de valeur nominale 1 000€, avec un coupon de 6% par an, échéance dans 10 ans, YTM de 5%:

```python
face_value = 1000
coupon_rate = 0.06
ytm = 0.05
periods = 10

# Prix de l'obligation
price = ActuarialFormulas.bond_price_coupon(face_value, coupon_rate, ytm, periods)
print(f"Prix de l'obligation: {price:.2f}€")
# Résultat: 1077.22€ (au-dessus du pair car coupon > YTM)

# Duration de Macaulay
mac_dur = ActuarialFormulas.bond_macaulay_duration(face_value, coupon_rate, ytm, periods)
print(f"Duration de Macaulay: {mac_dur:.2f} ans")
# Résultat: 7.89 ans

# Duration modifiée
mod_dur = ActuarialFormulas.bond_modified_duration(mac_dur, ytm)
print(f"Duration modifiée: {mod_dur:.2f}")
# Résultat: 7.52

# Convexité
convexity = ActuarialFormulas.bond_convexity(face_value, coupon_rate, ytm, periods)
print(f"Convexité: {convexity:.2f}")
# Résultat: 72.17

# Estimation de la variation de prix si le YTM augmente de 1%
yield_change = 0.01
price_change = ActuarialFormulas.bond_price_change_convexity(price, mod_dur, convexity, yield_change)
new_price = price + price_change
print(f"Nouveau prix estimé si YTM +1%: {new_price:.2f}€")
# Résultat: environ 1000.14€
```

### Exemple 5: Intérêts courus
Calculer les intérêts courus pour une obligation 45 jours après le dernier paiement de coupon:

```python
face_value = 1000
coupon_rate = 0.06
days_since_last = 45
days_in_period = 180  # Coupon semestriel

accrued = ActuarialFormulas.bond_accrued_interest(face_value, coupon_rate, days_since_last, days_in_period)
print(f"Intérêts courus: {accrued:.2f}€")
# Résultat: 15.00€

# Prix propre vs prix sale
clean_price = 1050.00
dirty_price = ActuarialFormulas.bond_dirty_price(clean_price, accrued)
print(f"Prix sale (dirty price): {dirty_price:.2f}€")
# Résultat: 1065.00€
```

## Variables et Notation

### Taux et Facteurs
- **i**: Taux d'intérêt effectif par période
- **r**: Taux d'intérêt nominal
- **d**: Taux d'escompte = i/(1+i)
- **v**: Facteur d'escompte = 1/(1+i)
- **n**: Nombre de périodes
- **m**: Fréquence de composition

### Mortalité et Assurances Vie
- **q_x**: Probabilité de décès à l'âge x
- **p_x**: Probabilité de survie à l'âge x
- **l_x**: Nombre de survivants à l'âge x
- **d_x**: Nombre de décès entre x et x+1
- **A_x**: Valeur actuelle d'une assurance vie
- **a_x**: Valeur actuelle d'une rente viagère
- **μ_x**: Force de mortalité à l'âge x

### Obligations
- **F**: Valeur nominale (face value) de l'obligation
- **C**: Paiement du coupon
- **c**: Taux du coupon (en pourcentage de la valeur nominale)
- **P**: Prix de l'obligation
- **YTM**: Rendement actuariel (yield to maturity)
- **D_Mac**: Duration de Macaulay
- **D_Mod**: Duration modifiée
- **Convexity**: Convexité de l'obligation
- **AI**: Intérêts courus (accrued interest)
- **Clean Price**: Prix propre (sans intérêts courus)
- **Dirty Price**: Prix sale (avec intérêts courus)

## Dépendances

- Python 3.6+
- PyQt5 (pour l'interface graphique)
- math (bibliothèque standard)

## Installation des dépendances

```bash
pip install PyQt5
```

## Tests

Pour tester le module:

```bash
python fichier/actuarial.py
```

Cela exécutera une série de tests de validation des formules.

## Références

Les formules implémentées sont basées sur les principes standards de la mathématique actuarielle tels que présentés dans:
- Bowers, N.L., et al. "Actuarial Mathematics" (2nd Edition)
- Dickson, D.C.M., Hardy, M.R., Waters, H.R. "Actuarial Mathematics for Life Contingent Risks"

## Licence

Ce module fait partie du projet SheetPass.
