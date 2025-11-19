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

L'interface comprend 4 onglets:
1. **Annuités**: Calculs d'annuités immédiates, anticipées et perpétuités
2. **Assurances Vie**: Primes uniques pour vie entière, temporaire et mixte
3. **Taux d'Intérêt**: Conversions de taux et facteurs d'escompte
4. **Mortalité**: Calculs de taux de mortalité et probabilités de survie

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

## Variables et Notation

- **i**: Taux d'intérêt effectif par période
- **r**: Taux d'intérêt nominal
- **d**: Taux d'escompte = i/(1+i)
- **v**: Facteur d'escompte = 1/(1+i)
- **n**: Nombre de périodes
- **m**: Fréquence de composition
- **q_x**: Probabilité de décès à l'âge x
- **p_x**: Probabilité de survie à l'âge x
- **l_x**: Nombre de survivants à l'âge x
- **d_x**: Nombre de décès entre x et x+1
- **A_x**: Valeur actuelle d'une assurance vie
- **a_x**: Valeur actuelle d'une rente viagère
- **μ_x**: Force de mortalité à l'âge x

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
