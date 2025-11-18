# SheetPass
Application PyQt5 de tableur (spreadsheet) en Python

## Structure du projet

```
SheetPass/
├── src/                    # Code source de l'application
│   ├── __init__.py
│   ├── fichier/           # Module de gestion des fichiers
│   │   ├── __init__.py
│   │   └── fusion.py      # Interface principale du tableur
│   └── ressources_rc.py   # Fichier de ressources Qt compilé
├── main.py                # Point d'entrée de l'application
├── SheetPass.spec         # Configuration PyInstaller
├── BUILDEXE.bat          # Script de build Windows
├── ressources.qrc        # Fichier de ressources Qt
├── ressources.bat        # Script de compilation des ressources
├── setup.iss             # Configuration Inno Setup
└── Image/                # Ressources images
```

## Installation

```bash
pip install PyQt5
```

## Utilisation

```bash
python main.py
```

## Build

Pour créer un exécutable Windows :
```bash
BUILDEXE.bat
```
