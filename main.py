# main.py
from module_saisie import saisir_plusieurs_etudiants
from module_fichier import enregistrer_etudiants, lire_etudiants, afficher_etudiants
from module_classement import classer_par_age, repartition_par_sexe

FICHIER = "etudiants.txt"

def menu():
    while True:
        print("\n--- Menu principal ---")
        print("1. Enregistrer un ou plusieurs étudiants")
        print("2. Afficher la liste des étudiants")
        print("3. Classer les étudiants par âge et afficher la répartition par sexe")
        print("4. Quitter")
        choix = input("Choix (1-4): ").strip()
        if choix == '1':
            etus = saisir_plusieurs_etudiants()
            if etus:
                enregistrer_etudiants(etus, filename=FICHIER, mode="a")
                print(f"{len(etus)} étudiant(s) enregistré(s) dans {FICHIER}.")
        elif choix == '2':
            etus = lire_etudiants(FICHIER)
            afficher_etudiants(etus)
        elif choix == '3':
            etus = lire_etudiants(FICHIER)
            if not etus:
                print("Aucun étudiant pour classer.")
                continue
            etus_tries = classer_par_age(etus)
            print("\nÉtudiants classés par âge (du plus âgé au plus jeune) :")
            afficher_etudiants(etus_tries)
            repart = repartition_par_sexe(etus)
            print("\nRépartition par sexe :")
            print(f"Hommes (M): {repart.get('M',0)}")
            print(f"Femmes (F): {repart.get('F',0)}")
            print(f"Autres: {repart.get('AUTRE',0)}")
        elif choix == '4':
            print("Au revoir.")
            break
        else:
            print("Choix invalide, réessayez.")

if __name__ == "__main__":
    menu()
