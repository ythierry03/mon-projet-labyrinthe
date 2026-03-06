#!/usr/bin/env python
# coding: utf-8

# In[ ]:


def mom_labyrinthe_accessible(taille): 

    import random
    random.seed(42)  # Fixe la graine pour obtenir toujours le même résultat (reproductibilité)
    accessible = False # Drapeau pour sortir de la boucle quand un chemin est trouvé

    # Boucle de génération : on recommence tant que S n'est pas relié à G
    while not accessible:
        # RÉINITIALISATION : On vide les listes de recherche pour chaque nouvelle grille
        ma_pile_OUT = [] # Liste des cases déjà visitées
        ma_pile_IN = []  # File d'attente (FIFO) pour les cases à explorer

        # 1. CRÉATION DE LA STRUCTURE DE BASE
        # Génère une matrice vide (espaces) de dimension 'taille x taille'
        grille = [[" " for _ in range(taille)] for _ in range(taille)]

        # Dessine les bordures extérieures avec des murs (#)
        for i in range(taille):
            grille[0][i] = grille[taille-1][i] = "#"  # Lignes haut/bas
            grille[i][0] = grille[i][taille-1] = "#"  # Colonnes gauche/droite

        # 2. PLACEMENT ALÉATOIRE DES OBSTACLES
        # Liste toutes les cases intérieures possibles
        mes_obstacles = [(x, y) for x in range(1, taille-1) for y in range(1, taille-1)]
        # Exclut les points S (1,1) et G (14,14) pour éviter de les boucher au départ
        couples_autorises = [c for c in mes_obstacles if c != (1, 1) and c != (14, 14)]
        # Sélectionne aléatoirement un nombre de murs (taille * 4)
        couples_48 = random.sample(couples_autorises, taille*4)

        # Place les murs sélectionnés dans la grille
        for x, y in couples_48:
            grille[x][y] = "#"

        # Positionne les symboles de départ (S) et d'arrivée (G)
        grille[1][1] = "S"
        grille[14][14] = "G"

        # 3. TEST DE CONNEXION (ALGORITHME BFS)
        point_S = (1, 1)
        ma_pile_IN.append(point_S)  # On commence par le point de départ
        ma_pile_OUT.append(point_S) # On le marque immédiatement comme visité

        # Exploration de la grille
        while ma_pile_IN:
            actuel = ma_pile_IN.pop(0) # Récupère le premier élément (Logique de File)

            # Si on sort de la file la coordonnée de G, le chemin existe !
            if actuel == (14, 14):
                accessible = True
                break # On arrête la recherche BFS

            # Définit les 4 directions : Haut, Bas, Gauche, Droite
            Branchements = [
                (actuel[0]-1, actuel[1]), (actuel[0]+1, actuel[1]),
                (actuel[0], actuel[1]-1), (actuel[0], actuel[1]+1)
            ]

            for voisin in Branchements:
                c1, c2 = voisin
                # Vérifie que le voisin est dans les limites de la grille (0 à 15)
                if 0 <= c1 < 16 and 0 <= c2 < 16:
                    # Si c'est un passage vide et qu'on ne l'a jamais visité
                    if grille[c1][c2] != "#" and voisin not in ma_pile_OUT:             
                        ma_pile_IN.append(voisin)  # On l'ajoute à la file d'attente
                        ma_pile_OUT.append(voisin) # On le marque "visité" pour ne plus y revenir

    return grille # Renvoie la grille une fois qu'un chemin valide a été confirmé


