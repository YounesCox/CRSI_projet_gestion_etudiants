# module_age.py
from datetime import datetime, date

def calculer_age(date_naissance_str: str) -> int:
    """
    Calcule l'âge en années à partir d'une date de naissance au format 'JJ/MM/AAAA'.

    Paramètres:
        date_naissance_str (str): date sous la forme 'JJ/MM/AAAA'.

    Retour:
        int: âge complet en années.

    Lève:
        ValueError: si le format de la date est incorrect ou si la date est dans le futur.
    """
    try:
        naissance = datetime.strptime(date_naissance_str, "%d/%m/%Y").date()
    except ValueError:
        raise ValueError("Format de date invalide. Utilisez JJ/MM/AAAA.")
    aujourd = date.today()
    if naissance > aujourd:
        raise ValueError("La date de naissance est dans le futur.")
    age = aujourd.year - naissance.year - ((aujourd.month, aujourd.day) < (naissance.month, naissance.day))
    return age