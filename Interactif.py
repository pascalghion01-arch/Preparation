def afficher_nom_pair_impair():
    # Étape 1 : demander les infos
    nom = input("Quel est ton nom ? ")
    nombre = int(input("Combien de fois veux-tu l'afficher ? "))

    # Étape 2 : boucle pour répéter
    for i in range(1, nombre + 1):
        if i % 2 == 0:
            print(i, "-", nom, "(Pair)")
        else:
            print(i, "-", nom, "(Impair)")

def tester_pair_impair():
    nombre = int(input("Donne un nombre : "))
    if nombre % 2 == 0:
        print(nombre, "est Pair")
    else:
        print(nombre, "est Impair")

def menu():
    while True:  # boucle infinie jusqu'à ce que l'utilisateur quitte
        print("\n--- MENU ---")
        print("1 - Afficher nom N fois avec pair/impair", 1)
        print("2 - Tester un nombre pair ou impair")
        print("q - Quitter")
        choix = input("Ton choix : ")

        if choix == "1":
            afficher_nom_pair_impair()
        elif choix == "2":
            tester_pair_impair()
        elif choix.lower() == "q":
            print("Au revoir !")
            break  # sort de la boucle et termine le programme
        else:
            print("Choix invalide")

# Lancement du menu
menu()
