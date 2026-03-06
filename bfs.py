#!/usr/bin/env python
# coding: utf-8

# In[ ]:


def ma_solution_BFS (laby): 
    # --- INITIALISATION BFS ---
    ma_pile_OUT = []  # Archives : stocke les dictionnaires des cases déjà traitées
    ma_pile_IN = []   # File (Queue) : cases découvertes à explorer (FIFO)
    visites = set()   # Ensemble ultra-rapide pour éviter de repasser sur une case
    parent_cible = [] # Liste finale pour stocker les coordonnées du chemin trouvé
    statistique = []  # Pour stocker [Nb_noeuds_visités, Longueur_chemin]

    # Création du nœud de départ avec métadonnées
    init_00 = {"rang": 0, "coordo": (1, 1), "parent": None}
    ma_pile_IN.append(init_00)    
    visites.add(init_00["coordo"]) 

    # --- BOUCLE PRINCIPALE (BFS) ---
    while ma_pile_IN:
        # 1. EXTRACTION : On récupère la case la plus ancienne (Largeur d'abord)
        actuel = ma_pile_IN.pop(0)
        ma_pile_OUT.append(actuel) 

        x, y = actuel["coordo"]

        # 2. CONDITION D'ARRÊT : Arrivée atteinte
        if (x, y) == (14, 14):
            # 2.1. On récupère le dernier nœud (la cible)
            actuel_pour_chemin = ma_pile_OUT[-1]

            # 2.2. RECONSTRUCTION DU CHEMIN : On remonte les ancêtres
            while actuel_pour_chemin is not None:
                parent_cible.append(actuel_pour_chemin["coordo"])
                parent_coords = actuel_pour_chemin["parent"]

                # On cherche dans les archives le dictionnaire qui possède ces coordonnées parent
                actuel_pour_chemin = next((item for item in ma_pile_OUT if item["coordo"] == parent_coords), None)

            # 2.3. Remise du chemin dans le bon sens (Départ -> Arrivée)
            parent_cible.reverse()

            # 2.4. MARQUAGE VISUEL du chemin sur la grille (étoiles)
            for c1, c2 in parent_cible:
                if (c1, c2) != (1, 1): # On garde 'S' visible
                    laby[c1][c2] = "*" 

            laby[14][14] = "G" # On s'assure que 'G' reste visible

            # Compilation des métriques de performance
            statistique.append(len(ma_pile_OUT))
            statistique.append(len(parent_cible))
            print("\nChemin solution BFS :", parent_cible)

            break # Sortie propre du while        

        # 3. EXPLORATION : Test des 4 voisins (H, B, G, D)
        Branchements = [
            (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)
        ]

        for c1, c2 in Branchements:
            # 4. FILTRES : Dans la grille, pas un mur (#), pas encore découvert
            if 0 <= c1 < 16 and 0 <= c2 < 16:
                if laby[c1][c2] != "#" and (c1, c2) not in visites:                
                    # Création du nœud voisin avec lien vers son parent (actuel)
                    nouveau_noeud = {
                        "rang": actuel["rang"] + 1, 
                        "coordo": (c1, c2),
                        "parent": (x, y)           
                    }                

                    ma_pile_IN.append(nouveau_noeud) 
                    visites.add((c1, c2)) # On le marque "vu" AVANT de l'ajouter
                    laby[c1][c2] = "p"    # 'p' pour visualiser l'exploration globale

    # --- AFFICHAGE FINAL ---
    for ligne in laby:
        print(" ".join(ligne))

    return statistique

