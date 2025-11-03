# module_classement.py
from collections import Counter

def classer_par_age(etudiants: list) -> list:
    """
    Retourne une nouvelle liste triée par âge décroissant (plus âgé -> plus jeune).
    Les étudiants sans âge connu (None) sont placés à la fin.
    """
    return sorted(etudiants, key=lambda e: (-(e['age']) if isinstance(e.get('age'), int) else float('inf')))

def repartition_par_sexe(etudiants: list) -> dict:
    """
    Retourne un dictionnaire {'M': nb_hommes, 'F': nb_femmes, 'AUTRE': nb_autre}
    """
    sexes = [ (e.get('sexe') or '').upper() for e in etudiants ]
    c = Counter()
    for s in sexes:
        if s == 'M':
            c['M'] += 1
        elif s == 'F':
            c['F'] += 1
        else:
            c['AUTRE'] += 1
    return dict(c)
