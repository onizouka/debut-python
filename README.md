# Projet Python — Faker & Tabulate

Guide complet pour initialiser un projet Python utilisant **Faker** (génération de données fictives) et **Tabulate** (affichage en tableaux).

---

##  Prérequis

Avant de commencer, assurez-vous d'avoir installé :

- **Python 3.8+** → [python.org](https://www.python.org/downloads/)
- **pip** (inclus avec Python)

Vérifiez vos versions :

```bash
python --version
pip --version
```

---

##  Structure du projet

```
mon_projet/
│
├── venv/                  # Environnement virtuel (généré automatiquement)
├── main.py                # Script principal
├── requirements.txt       # Dépendances du projet
└── README.md              # Ce fichier
```

---

##  Étapes d'initialisation

### 1. Créer le dossier du projet

```bash
mkdir mon_projet
cd mon_projet
```

---

### 2. Créer un environnement virtuel

L'environnement virtuel isole les dépendances de votre projet des autres projets Python.

```bash
# Créer l'environnement virtuel
python -m venv venv
```

---

### 3. Activer l'environnement virtuel

>  Cette étape est **obligatoire** à chaque nouvelle session de terminal.

**Sur macOS / Linux :**

```bash
source venv/bin/activate
```

**Sur Windows (CMD) :**

```bash
venv\Scripts\activate.bat
```

**Sur Windows (PowerShell) :**

```bash
venv\Scripts\Activate.ps1
```

 Une fois activé, votre terminal affichera le préfixe `(venv)` :

```
(venv) $
```

---

### 4. Installer les dépendances

```bash
pip install faker tabulate
```

**Détail des packages :**

|Package|Version recommandée|Description|
|---|---|---|
|`faker`|≥ 24.0|Génère des données fictives réalistes|
|`tabulate`|≥ 0.9|Affiche des données sous forme de tableaux formatés|

---

### 5. Geler les dépendances

Sauvegardez les versions exactes pour garantir la reproductibilité du projet :

```bash
pip freeze > requirements.txt
```

Le fichier `requirements.txt` ressemblera à :

```
Faker==24.2.0
tabulate==0.9.0
```

---

### 6. Créer le script principal

Créez un fichier `main.py` avec le contenu suivant :

```python
from faker import Faker
from tabulate import tabulate

# Initialiser Faker en français
fake = Faker('fr_FR')

# Générer des données fictives
utilisateurs = []
for _ in range(10):
    utilisateurs.append({
        "Nom":            fake.last_name(),
        "Prénom":         fake.first_name(),
        "Email":          fake.email(),
        "Ville":          fake.city(),
        "Téléphone":      fake.phone_number(),
        "Date naissance": fake.date_of_birth(minimum_age=18, maximum_age=65).strftime("%d/%m/%Y"),
    })

# Afficher le tableau
print(tabulate(utilisateurs, headers="keys", tablefmt="rounded_outline"))
```

---

### 7. Exécuter le script

```bash
python main.py
```

**Résultat attendu :**

```
╭──────────┬───────────┬──────────────────────────┬───────────────┬──────────────────┬──────────────────╮
│ Nom      │ Prénom    │ Email                    │ Ville         │ Téléphone        │ Date naissance   │
├──────────┼───────────┼──────────────────────────┼───────────────┼──────────────────┼──────────────────┤
│ Dupont   │ Marie     │ marie.d@example.com      │ Lyon          │ 06 12 34 56 78   │ 15/03/1990       │
│ Martin   │ Jean      │ jmartin@example.fr       │ Paris         │ +33 1 23 45 67   │ 22/07/1985       │
╰──────────┴───────────┴──────────────────────────┴───────────────┴──────────────────┴──────────────────╯

```

---

##  Réinstaller le projet sur une autre machine

Si vous clonez le projet ailleurs, il suffit de :

```bash
# 1. Créer et activer l'environnement virtuel
python -m venv venv
source venv/bin/activate  # ou venv\Scripts\activate sur Windows

# 2. Installer les dépendances depuis le fichier requirements.txt
pip install -r requirements.txt

# 3. Lancer le script
python main.py
```

---

##  Référence rapide — Faker

### Locales disponibles

```python
Faker('fr_FR')   # Français
Faker('en_US')   # Anglais (États-Unis)
Faker('de_DE')   # Allemand
Faker('es_ES')   # Espagnol
Faker('ja_JP')   # Japonais
```

### Données générables

```python
fake.name()                  # Nom complet
fake.first_name()            # Prénom
fake.last_name()             # Nom de famille
fake.email()                 # Email
fake.phone_number()          # Téléphone
fake.address()               # Adresse complète
fake.city()                  # Ville
fake.country()               # Pays
fake.postcode()              # Code postal
fake.date_of_birth()         # Date de naissance
fake.date_this_decade()      # Date dans la décennie
fake.company()               # Nom d'entreprise
fake.job()                   # Intitulé de poste
fake.text(max_nb_chars=200)  # Texte aléatoire
fake.uuid4()                 # UUID unique
fake.boolean()               # True / False
fake.random_int(min=0, max=100)  # Entier aléatoire
```

---

##  Référence rapide — Tabulate

### Formats de tableau (`tablefmt`)

```python
tabulate(data, headers="keys", tablefmt="plain")           # Sans bordures
tabulate(data, headers="keys", tablefmt="simple")          # Séparateurs simples
tabulate(data, headers="keys", tablefmt="grid")            # Grille ASCII
tabulate(data, headers="keys", tablefmt="rounded_outline") # Bordures arrondies ╭──╮
tabulate(data, headers="keys", tablefmt="heavy_outline")   # Bordures épaisses ┏━━┓
tabulate(data, headers="keys", tablefmt="html")            # Export HTML <table>
tabulate(data, headers="keys", tablefmt="latex")           # Export LaTeX
tabulate(data, headers="keys", tablefmt="csv")             # Format CSV
tabulate(data, headers="keys", tablefmt="tsv")             # Format TSV
```

### Options utiles

```python
# Alignement des colonnes
tabulate(data, headers="keys", colalign=("left", "center", "right"))

# Nombre de décimales
tabulate(data, headers="keys", floatfmt=".2f")

# Afficher les indices de lignes
tabulate(data, headers="keys", showindex=True)
```

---

##  Désactiver l'environnement virtuel

Quand vous avez terminé de travailler sur le projet :

```bash
deactivate
```

---

## 🔗 Ressources

- [Documentation Faker](https://faker.readthedocs.io/)
- [Documentation Tabulate](https://pypi.org/project/tabulate/)
- [Python venv](https://docs.python.org/fr/3/library/venv.html)