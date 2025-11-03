# module_fichier.py
import os

FICHIER_DEFAUT = "etudiants.txt"
SEP = "|"  # séparateur choisi pour garantir robustesse

def formater_etudiant_ligne(e: dict) -> str:
    """
    Formate un dictionnaire étudiant en une ligne texte.
    Ordre: Nom|Prénom|Sexe|DateNaissance|Âge|Numéro|Filière
    """
    champs = [
        e.get('nom',''),
        e.get('prenom',''),
        e.get('sexe',''),
        e.get('date_naissance',''),
        str(e.get('age','')),
        e.get('numero',''),
        e.get('filiere','')
    ]
    return SEP.join(champs)

def enregistrer_etudiants(liste_etudiants: list, filename: str = FICHIER_DEFAUT, mode: str = "a") -> None:
    """
    Enregistre une liste d'étudiants dans le fichier.
    mode: "a" pour append, "w" pour écraser.
    """
    os.makedirs(os.path.dirname(filename), exist_ok=True) if os.path.dirname(filename) else None
    with open(filename, mode, encoding='utf-8') as f:
        for e in liste_etudiants:
            ligne = formater_etudiant_ligne(e)
            f.write(ligne + "\n")

def lire_etudiants(filename: str = FICHIER_DEFAUT) -> list:
    """
    Lit le fichier et retourne la liste des étudiants sous forme de dicts.
    Si le fichier n'existe pas, retourne [].
    """
    if not os.path.exists(filename):
        return []
    etudiants = []
    with open(filename, 'r', encoding='utf-8') as f:
        for lineno, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            parts = line.split(SEP)
            if len(parts) != 7:
                # ligne mal formée : on ignore ou on pourrait logger
                print(f"Attention: ligne {lineno} mal formée dans {filename}: {line}")
                continue
            nom, prenom, sexe, date_naissance, age, numero, filiere = parts
            try:
                age_int = int(age)
            except ValueError:
                age_int = None
            etudiants.append({
                'nom': nom,
                'prenom': prenom,
                'sexe': sexe,
                'date_naissance': date_naissance,
                'age': age_int,
                'numero': numero,
                'filiere': filiere
            })
    return etudiants

def afficher_etudiants(etudiants: list) -> None:
    """
    Affiche joliment la liste des étudiants.
    """
    if not etudiants:
        print("Aucun étudiant trouvé.")
        return
    header = f"{'Nom':20} {'Prénom':20} {'Sexe':4} {'DateNaiss.':12} {'Âge':3} {'Numéro':10} {'Filière'}"
    print(header)
    print("-" * len(header))
    for e in etudiants:
        print(f"{e['nom'][:20]:20} {e['prenom'][:20]:20} {e['sexe']:4} {e['date_naissance']:12} {str(e['age']):3} {e['numero'][:10]:10} {e['filiere']}")
