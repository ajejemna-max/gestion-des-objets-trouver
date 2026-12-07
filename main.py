
liste_objets = []

while True:

    print("\n====================================")
    print("       GESTION DES OBJETS TROUVES")
    print("====================================")

    print("1. Declarer un objet perdu")
    print("2. Declarer un objet trouve")
    print("3. Rechercher un objet")
    print("4. Afficher tous les objets")
    print("5. Modifier l'etat d'un objet")
    print("6. Enregistrer la restitution")
    print("0. Quitter")

    choix = input("\nDonner votre choix : ")

    # OPTION 1 : DECLARER UN OBJET PERDU

    if choix == "1":

        print("\n--- DECLARATION D'UN OBJET PERDU ---")

        nom = input("Nom de l'objet : ")
        categorie = input("Categorie : ")
        description = input("Description : ")
        date = input("Date de perte : ")
        lieu = input("Lieu de perte : ")

        objet = {
            "nom": nom,
            "categorie": categorie,
            "description": description,
            "date": date,
            "lieu": lieu,
            "etat": "Perdu"
        }

        liste_objets.append(objet)

        print("Objet perdu ajoute avec succes !")

    # OPTION 2 : DECLARER UN OBJET TROUVE

    elif choix == "2":

        print("\n--- DECLARATION D'UN OBJET TROUVE ---")

        nom = input("Nom de l'objet : ")
        categorie = input("Categorie : ")
        description = input("Description : ")
        date = input("Date de decouverte : ")
        lieu = input("Lieu de decouverte : ")

        objet = {
            "nom": nom,
            "categorie": categorie,
            "description": description,
            "date": date,
            "lieu": lieu,
            "etat": "Trouve"
        }

        liste_objets.append(objet)

        print("Objet trouve ajoute avec succes !")

    # OPTION 3 : RECHERCHER UN OBJET

    elif choix == "3":

        print("\n--- RECHERCHE D'UN OBJET ---")

        nom_recherche = input("Donner le nom de l'objet : ")

        trouve = False

        for objet in liste_objets:

            if objet["nom"].lower() == nom_recherche.lower():

                print("\nObjet trouve !")
                print("Nom :", objet["nom"])
                print("Categorie :", objet["categorie"])
                print("Description :", objet["description"])
                print("Date :", objet["date"])
                print("Lieu :", objet["lieu"])
                print("Etat :", objet["etat"])

                trouve = True

        if not trouve:
            print("Objet introuvable.")

    # OPTION 4 : AFFICHER TOUS LES OBJETS

    elif choix == "4":

        print("\n--- LISTE DE TOUS LES OBJETS ---")

        if len(liste_objets) == 0:

            print("Aucun objet enregistre.")

        else:

            for objet in liste_objets:

                print("\n--------------------------")
                print("Nom :", objet["nom"])
                print("Categorie :", objet["categorie"])
                print("Description :", objet["description"])
                print("Date :", objet["date"])
                print("Lieu :", objet["lieu"])
                print("Etat :", objet["etat"])

    # OPTION 5 : MODIFIER L'ETAT D'UN OBJET

    elif choix == "5":

        print("\n--- MODIFICATION DE L'ETAT ---")

        nom_recherche = input("Nom de l'objet : ")

        trouve = False

        for objet in liste_objets:

            if objet["nom"].lower() == nom_recherche.lower():

                print("Etat actuel :", objet["etat"])

                nouvel_etat = input(
                    "Nouvel etat (Perdu / Trouve / Restitue) : "
                ).capitalize()

                if nouvel_etat in ["Perdu", "Trouve", "Restitue"]:

                    objet["etat"] = nouvel_etat

                    print("Etat modifie avec succes !")

                else:

                    print("Etat invalide !")

                trouve = True
                break

        if not trouve:
            print("Objet introuvable.")

    # OPTION 6 : ENREGISTRER LA RESTITUTION

    elif choix == "6":

        print("\n--- ENREGISTRER LA RESTITUTION ---")

        nom_recherche = input("Nom de l'objet restitue : ")

        trouve = False

        for objet in liste_objets:

            if objet["nom"].lower() == nom_recherche.lower():

                objet["etat"] = "Restitue"

                print("Restitution enregistree avec succes !")

                trouve = True
                break

        if not trouve:
            print("Objet introuvable.")

    # OPTION 0 : QUITTER

    elif choix == "0":

        print("Au revoir !")
        break

    # CHOIX INVALIDE

    else:

        print("Choix invalide. Veuillez reessayer.")
