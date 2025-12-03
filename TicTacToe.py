import random

# Initialisation des variables
case = " "
signe = ("X", "O")

# Affichage du plateau
def aff_plateau(plateau):
    print("----+---+----")
    for i in range(9):
        print("|", plateau[i], end=" ")
        if i % 3 == 2:
            print("|")
            print("----+---+----")

# Vérification des conditions de victoire
def victoire(plateau):
    combos = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a,b,c in combos:
        if plateau[a] != case and plateau[a] == plateau[b] == plateau[c]:
            return True
    return False

# Fonctions IA
def coups_possibles(plateau):
    return [i for i in range(9) if plateau[i] == case]

# IA facile 
def ia_facile(plateau):
    return random.choice(coups_possibles(plateau))

# IA intermédiaire 
def ia_intermediaire(plateau, ia_signe, joueur_signe):
    # gagner si possible
    for pos in coups_possibles(plateau):
        copie = plateau[:]
        copie[pos] = ia_signe
        if victoire(copie):
            return pos
    # bloquer l'adversaire
    for pos in coups_possibles(plateau):
        copie = plateau[:]
        copie[pos] = joueur_signe
        if victoire(copie):
            return pos
    # sinon aléatoire
    return ia_facile(plateau)

# IA impossible 
def minimax(plateau, joueur, ia_signe, joueur_signe):
    if victoire(plateau):
        return 1 if joueur != ia_signe else -1
    if case not in plateau:
        return 0
    if joueur == ia_signe:
        best = -999
        for pos in coups_possibles(plateau):
            copie = plateau[:]
            copie[pos] = ia_signe
            score = minimax(copie, joueur_signe, ia_signe, joueur_signe)
            best = max(best, score)
        return best
    else:
        best = 999
        for pos in coups_possibles(plateau):
            copie = plateau[:]
            copie[pos] = joueur_signe
            score = minimax(copie, ia_signe, ia_signe, joueur_signe)
            best = min(best, score)
        return best

def ia_impossible(plateau, ia_signe, joueur_signe):
    meilleur_score = -999
    meilleur_coup = None
    for pos in coups_possibles(plateau):
        copie = plateau[:]
        copie[pos] = ia_signe
        score = minimax(copie, joueur_signe, ia_signe, joueur_signe)
        if score > meilleur_score:
            meilleur_score = score
            meilleur_coup = pos
    return meilleur_coup

# Tour du joueur 
def tour_joueur(plateau, joueur):
    while True:
        try:
            choix = int(input(f"Joueur {joueur}, choisissez une case (1-9) : ")) - 1
        except:
            print("Entrée invalide.")
            continue
        if choix in range(9) and plateau[choix] == case:
            return choix
        print("Case invalide ou déjà prise.")

# Partie principale
def partie():
    plateau = [case for _ in range(9)]
    joueur = signe[0]  # X commence

    # Choix du mode
    mode = input("Mode de jeu :\n1 = 2 joueurs\n2 = vs IA\nChoix : ")
    difficulte = None
    # Choix de la difficulté
    if mode == "2":
        print("Difficulté :\n1 = Facile\n2 = Intermédiaire\n3 = Impossible")
        difficulte = input("Choix : ")
        joueur_signe = signe[0]
        ia_signe = signe[1]

    while True:
        aff_plateau(plateau)

        if mode == "1" or joueur == joueur_signe:
            pos = tour_joueur(plateau, joueur)
        else:
            print("L'IA réfléchit...")
            if difficulte == "1":
                pos = ia_facile(plateau)
            elif difficulte == "2":
                pos = ia_intermediaire(plateau, ia_signe, joueur_signe)
            else:
                pos = ia_impossible(plateau, ia_signe, joueur_signe)

        plateau[pos] = joueur

        # Vérification victoire
        if victoire(plateau):
            aff_plateau(plateau)
            print(f"Le joueur {joueur} gagne !")
            break

        if case not in plateau:
            aff_plateau(plateau)
            print("Match nul !")
            break

        # changer de joueur
        joueur = signe[0] if joueur == signe[1] else signe[1]

# Lancer la partie
partie()
