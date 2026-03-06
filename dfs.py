#!/usr/bin/env python
# coding: utf-8

# In[ ]:


def ma_solution_DFS (laby): 
    # --- INITIALISATION DFS ---
    ma_pile_OUT = []  # Archives : stocke les dictionnaires des cases explorées
    ma_pile_IN = []   # Pile (Stack) : stocke les cases à explorer (Logique LIFO)
    visites = set()   # Ensemble pour une vérification instantanée des doublons
    parent_cible = [] # Contiendra le chemin final du départ à l'arrivée
    statistique = []  # [Nb_noeuds_visités, Longueur_chemin]

    # Création du nœud racine (Départ)
    init_00 = {"rang": 0, "coordo": (1, 1), "parent": None}
    ma_pile_IN.append(init_00)    
    visites.add(init_00["coordo"]) 

    # --- BOUCLE PRINCIPALE (DFS) ---
    while ma_pile_IN:
        # 1. EXTRACTION : .pop() retire le DERNIER élément ajouté (on plonge en profondeur)
        actuel = ma_pile_IN.pop()
        ma_pile_OUT.append(actuel) 

        x, y = actuel["coordo"]

        # 2. CONDITION D'ARRÊT : Cible (14, 14) atteinte
        if (x, y) == (14, 14):
            # 2.1. Initialisation de la remontée avec le dernier nœud (la cible)
            actuel_pour_chemin = ma_pile_OUT[-1]

            # 2.2. RECONSTRUCTION DU CHEMIN : On remonte de parent en parent
            while actuel_pour_chemin is not None:
                parent_cible.append(actuel_pour_chemin["coordo"])
                parent_coords = actuel_pour_chemin["parent"]

                # Recherche du dictionnaire parent dans les archives
                actuel_pour_chemin = next((item for item in ma_pile_OUT if item["coordo"] == parent_coords), None)

            # 2.3. Inversion de la liste pour aller du Départ vers l'Arrivée
            parent_cible.reverse()

            # 2.4. Marquage visuel du chemin solution sur la grille
            for c1, c2 in parent_cible:
                if (c1, c2) != (1, 1): # Préserve l'affichage du point de départ 'S'
                    laby[c1][c2] = "*" 

            laby[14][14] = "G" # Assure l'affichage de l'arrivée

            # Stockage des métriques
            statistique.append(len(ma_pile_OUT))
            statistique.append(len(parent_cible))
            print("\nChemin solution DFS :", parent_cible)

            break # Sortie immédiate de la boucle une fois la solution trouvée        

        # 3. EXPLORATION DES VOISINS (Haut, Bas, Gauche, Droite)
        Branchements = [
            (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)
        ]

        for c1, c2 in Branchements:
            # 4. FILTRES : Dans la grille, pas un mur (#), pas encore visité
            if 0 <= c1 < 16 and 0 <= c2 < 16:
                if laby[c1][c2] != "#" and (c1, c2) not in visites:                
                    # Création du nœud enfant avec lien vers son parent
                    nouveau_noeud = {
                        "rang": actuel["rang"] + 1, 
                        "coordo": (c1, c2),
                        "parent": (x, y)           
                    }                

                    ma_pile_IN.append(nouveau_noeud) 
                    visites.add((c1, c2)) # Marquage immédiat pour éviter les cycles
                    laby[c1][c2] = "p"    # 'p' marque l'ensemble des zones explorées

    # --- AFFICHAGE FINAL ---
    for ligne in laby:
        print(" ".join(ligne))

    return statistique

