
import tkinter as tk

 
# ETAT FINAL DU PUZZLE
ETAT_FINAL = [1, 2, 3,
              8, 0, 4,
              7, 6, 5]

 
# HEURISTIQUE
def h(etat, ETAT_FINAL):

    # Nombre de cases mal placees

    nb_mal = 0

    for i in range(len(etat)):

        if etat[i] != 0 and etat[i] != ETAT_FINAL[i]:
            nb_mal += 1

    return nb_mal


 
# FONCTION SWAP
def SWAP(liste, i, j):

    temp = liste[i]
    liste[i] = liste[j]
    liste[j] = temp


 
# GENERER LES SUCCESSEURS
def successeurs(etat):

    successeur_liste = []

    # Position de la case vide

    position_vide = etat.index(0)

    ligne = position_vide // 3
    colone = position_vide % 3

    # Mouvements possibles

    mouvements = [[-1, 0], [1, 0],
                  [0, -1], [0, 1]]

    for dl, dc in mouvements:

        nov_ligne = ligne + dl
        nov_colone = colone + dc

        # Verifier les limites de la grille

        if 0 <= nov_ligne < 3 and 0 <= nov_colone < 3:

            nov_position = nov_ligne * 3 + nov_colone

            copie = list(etat)

            SWAP(copie, position_vide, nov_position)

            successeur_liste.append(copie)

    return successeur_liste


 
# RECONSTRUIRE LE CHEMIN
def reconstruire(CLOSED, noeud):

    chemin = [noeud[0]]

    parent = noeud[2]

    while parent is not None:

        chemin.append(parent)

        for n in CLOSED:

            if n[0] == parent:
                parent = n[2]
                break

    chemin.reverse()

    return chemin


 
# ALGORITHME A*
def Astar(s, obj):

    OPEN = [[s, 0, None]]

    CLOSED = []

    while len(OPEN) > 0:

        meilleur = 0

        for i in range(len(OPEN)):

            f_i = OPEN[i][1] + h(OPEN[i][0], obj)

            f_m = OPEN[meilleur][1] + h(OPEN[meilleur][0], obj)

            if f_i < f_m:
                meilleur = i

        noeud = OPEN.pop(meilleur)

        etat, g, parent = noeud

        CLOSED.append(noeud)

        if etat == obj:
            return reconstruire(CLOSED, noeud)

        for voisin in successeurs(etat):

            deja_explore = False

            for n in CLOSED:

                if n[0] == voisin:
                    deja_explore = True
                    break

            if not deja_explore:

                deja_dans_open = False

                for n in OPEN:

                    if n[0] == voisin:
                        deja_dans_open = True
                        break

                if not deja_dans_open:
                    OPEN.append([voisin, g + 1, etat])

    return None

 
# PARTIE GRAPHIQUE
etat_courant = list(ETAT_FINAL)

boutons = []

nb_coups = 0

chemin_solution = []

animation_en_cours = False


 
# AFFICHER LE PLATEAU
def actualiser_plateau():

    for k in range(9):

        if etat_courant[k] == 0:

            boutons[k].config(text="")

        else:

            boutons[k].config(text=str(etat_courant[k]))

    label_coups.config(
        text="Nombre de coups : " + str(nb_coups)
    )

    label_h_courant.config(
        text="Heuristique actuelle : " +
        str(h(etat_courant, ETAT_FINAL))
    )


# VERIFIER LA VICTOIRE
def verifier_victoire():

    if etat_courant == ETAT_FINAL:

        label_message.config(
            text="Bravo ! Puzzle resolu !",
            fg="green"
        )

        return True

    return False



# DEPLACEMENT DES CASES
def clic(i):

    global nb_coups

    if animation_en_cours:
        return

    position_vide = etat_courant.index(0)

    # Verifier si la case est adjacente a la case vide

    if abs(i // 3 - position_vide // 3) + \
       abs(i % 3 - position_vide % 3) == 1:

        SWAP(etat_courant, i, position_vide)

        nb_coups += 1

        actualiser_plateau()

        label_message.config(text="")

        verifier_victoire()

 
# REINITIALISER LE JEU
def reinitialiser():

    global nb_coups
    global chemin_solution

    if animation_en_cours:
        return

    etat_courant[:] = ETAT_FINAL

    nb_coups = 0

    chemin_solution = []

    liste_etapes.delete(0, tk.END)

    label_resultat.config(
        text="Resultat de l'algorithme A*"
    )

    label_etapes.config(
        text="Nombre d'etapes : 0"
    )

    label_solution.config(
        text="Nombre de coups de la solution : 0"
    )

    label_message.config(
        text="Jeu reinitialise",
        fg="black"
    )

    actualiser_plateau()


 
# MELANGER LE PUZZLE
def melanger():

    global nb_coups
    global chemin_solution

    if animation_en_cours:
        return

    # Partir de l'etat final

    etat_courant[:] = ETAT_FINAL

    ancien_vide = -1

    # Effectuer 30 mouvements aleatoires

    import random

    for _ in range(30):

        voisins = successeurs(etat_courant)

        position_vide = etat_courant.index(0)

        choix = []

        for voisin in voisins:

            nouvelle_position = voisin.index(0)

            if nouvelle_position != ancien_vide:
                choix.append(voisin)

        if len(choix) == 0:
            choix = voisins

        nouvel_etat = random.choice(choix)

        ancien_vide = position_vide

        etat_courant[:] = nouvel_etat

    nb_coups = 0

    chemin_solution = []

    liste_etapes.delete(0, tk.END)

    label_resultat.config(
        text="Resultat de l'algorithme A*"
    )

    label_etapes.config(
        text="Nombre d'etapes : 0"
    )

    label_solution.config(
        text="Nombre de coups de la solution : 0"
    )

    label_message.config(
        text="A vous de jouer !",
        fg="black"
    )

    actualiser_plateau()

 
# AFFICHER LA SOLUTION DANS LE PLATEAU
def afficher_etapes(indice=0):

    global nb_coups
    global animation_en_cours

    if indice < len(chemin_solution):

        etat = chemin_solution[indice]

        etat_courant[:] = etat

        nb_coups = indice

        actualiser_plateau()

        label_message.config(
            text="Etape " + str(indice) +
            " / " + str(len(chemin_solution) - 1),
            fg="blue"
        )

        window.after(
            700,
            lambda: afficher_etapes(indice + 1)
        )

    else:

        animation_en_cours = False

        label_message.config(
            text="Solution terminee !",
            fg="green"
        )

        verifier_victoire()


 
# APPLIQUER L'ALGORITHME A*
def resoudre():

    global chemin_solution
    global animation_en_cours

    if animation_en_cours:
        return

    initial = list(etat_courant)

    # Application de l'algorithme A*

    chemin_solution = Astar(initial, ETAT_FINAL)

    # Effacer les anciens resultats

    liste_etapes.delete(0, tk.END)

    if chemin_solution is None:

        label_resultat.config(
            text="Aucune solution trouvee",
            fg="red"
        )

        return

    # Afficher le resultat

    label_resultat.config(
        text="Solution trouvee avec A* !",
        fg="green"
    )

    label_solution.config(
        text="Nombre de coups de la solution : " +
        str(len(chemin_solution) - 1)
    )

    label_etapes.config(
        text="Nombre d'etapes : " +
        str(len(chemin_solution))
    )

    # Afficher les informations de chaque etat

    for g in range(len(chemin_solution)):

        etat = chemin_solution[g]

        hn = h(etat, ETAT_FINAL)

        ligne = (
            "Etape " + str(g) +
            " | g = " + str(g) +
            " | h = " + str(hn) +
            " | f = " + str(g + hn)
        )

        liste_etapes.insert(tk.END, ligne)

    # Lancer l'animation

    if len(chemin_solution) > 1:

        animation_en_cours = True

        afficher_etapes(0)

    else:

        verifier_victoire()


 
# CREATION DE LA FENETRE
 
window = tk.Tk()

window.title("Jeu de Taquin - A*")

window.geometry("470x680")

window.resizable(False, False)


 
# TITRE
titre = tk.Label(
    window,
    text="JEU DE TAQUIN",
    font=("Arial", 22, "bold")
)

titre.pack(pady=10)

 
# INFORMATIONS DU JEU
label_coups = tk.Label(
    window,
    text="Nombre de coups : 0",
    font=("Arial", 12, "bold")
)

label_coups.pack(pady=3)


label_h_courant = tk.Label(
    window,
    text="Heuristique actuelle : 0",
    font=("Arial", 11)
)

label_h_courant.pack(pady=3)

# PLATEAU
plateau = tk.Frame(window)

plateau.pack(pady=10)


 
# CREATION DES BOUTONS
for i in range(9):

    if etat_courant[i] == 0:
        texte = ""
    else:
        texte = str(etat_courant[i])

    bouton = tk.Button(
        plateau,
        text=texte,
        font=("Arial", 20, "bold"),
        width=5,
        height=2,
        command=lambda i=i: clic(i)
    )

    bouton.grid(
        row=i // 3,
        column=i % 3,
        padx=3,
        pady=3
    )

    boutons.append(bouton)


 
# MESSAGE
label_message = tk.Label(
    window,
    text="Melangez le plateau pour commencer !",
    font=("Arial", 11, "bold")
)

label_message.pack(pady=5)


 
# BOUTONS DE COMMANDE
frame_commandes = tk.Frame(window)

frame_commandes.pack(pady=8)


btn_melanger = tk.Button(
    frame_commandes,
    text="Melanger",
    font=("Arial", 11, "bold"),
    width=12,
    command=melanger
)

btn_melanger.grid(row=0, column=0, padx=5)


btn_reset = tk.Button(
    frame_commandes,
    text="Reinitialiser",
    font=("Arial", 11, "bold"),
    width=12,
    command=reinitialiser
)

btn_reset.grid(row=0, column=1, padx=5)


 
# BOUTON A*
btn_resoudre = tk.Button(
    window,
    text="APPLIQUER L'ALGORITHME A*",
    font=("Arial", 12, "bold"),
    command=resoudre
)

btn_resoudre.pack(pady=8)


 
# ZONE RESULTAT A*
 

resultat = tk.LabelFrame(
    window,
    text="Resultat de l'algorithme A*",
    font=("Arial", 12, "bold"),
    padx=10,
    pady=5
)

resultat.pack(pady=8)


label_resultat = tk.Label(
    resultat,
    text="En attente...",
    font=("Arial", 11, "bold")
)

label_resultat.pack(pady=3)


label_solution = tk.Label(
    resultat,
    text="Nombre de coups de la solution : 0",
    font=("Arial", 10)
)

label_solution.pack(pady=3)


label_etapes = tk.Label(
    resultat,
    text="Nombre d'etapes : 0",
    font=("Arial", 10)
)

label_etapes.pack(pady=3)

# LISTE DES ETAPES
liste_etapes = tk.Listbox(
    resultat,
    width=43,
    height=7,
    font=("Arial", 10)
)

liste_etapes.pack(pady=5)

# LANCEMENT DE L'INTERFACE 
actualiser_plateau()

window.mainloop()