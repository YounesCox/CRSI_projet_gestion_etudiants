# module_saisie.py
from module_age import calculer_age

def valider_sexe(s: str) -> str:
    """
    Valide le champ sexe. Retourne 'M' ou 'F'.
    Accepte: 'M', 'F', 'H', 'FEMME', 'HOMME' (insensible à la casse).
    """
    s = s.strip().lower()
    if s in ('m', 'homme', 'h', 'male', 'masculin'):
        return 'M'
    if s in ('f', 'femme', 'female', 'feminine'):
        return 'F'
    raise ValueError("Sexe invalide. Entrez 'M' ou 'F'.")

def saisir_un_etudiant() -> dict:
    """
    Saisie interactive d'un étudiant. Retourne un dictionnaire:
    {'nom','prenom','sexe','date_naissance','age','numero','filiere'}.
    Lève ValueError si un champ est invalide.
    """
    nom = input("Nom: ").strip()
    prenom = input("Prénom: ").strip()
    sexe_input = input("Sexe (M/F): ").strip()
    sexe = valider_sexe(sexe_input)
    date_naissance = input("Date de naissance (JJ/MM/AAAA): ").strip()
    age = calculer_age(date_naissance)  # peut lever ValueError
    numero = input("Numéro d'identification: ").strip()
    filiere = input("Filière: ").strip()
    return {
        'nom': nom,
        'prenom': prenom,
        'sexe': sexe,
        'date_naissance': date_naissance,
        'age': age,
        'numero': numero,
        'filiere': filiere
    }

def saisir_plusieurs_etudiants() -> list:
    """
    Permet la saisie d'un ou plusieurs étudiants.
    Retourne la liste des dictionnaires étudiants.
    """
    etudiants = []
    while True:
        print("\n--- Saisie d'un étudiant ---")
        try:
            etu = saisir_un_etudiant()
            etudiants.append(etu)
            print("Étudiant saisi :", etu['nom'], etu['prenom'], "- âge:", etu['age'])
        except Exception as e:
            print("Erreur lors de la saisie :", e)
            continuer = input("Réessayer cet étudiant ? (o/n) : ").strip().lower()
            if continuer == 'o':
                continue
        rep = input("Ajouter un autre étudiant ? (o/n) : ").strip().lower()
        if rep != 'o':
            break
    return etudiants
