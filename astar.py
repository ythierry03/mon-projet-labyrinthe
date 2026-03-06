#!/usr/bin/env python
# coding: utf-8

# In[ ]:


def ma_solution_Astar (laby): 

    # --- INITIALISATION A* ---
    ma_pile_OUT = []  # Archives des nœuds explorés
    ma_pile_IN = []   # Liste des nœuds à explorer (Frontière)
    visites = set()   # Ensemble pour éviter de traiter deux fois la même coordonnée
    parent_cible = [] # Liste pour la reconstruction du chemin final
    statistique = []  # [Nb_noeuds_visités, Longueur_chemin]

    # Création du point de départ avec heuristique (hx) et coût total estimé (fx)
    # hx : distance de Manhattan estimée jusqu'à (14,14)
    # fx : coût réel parcouru (rang) + estimation (hx)
    init_00 = {"rang": 0, "coordo": (1, 1), "parent": None, "hx": 26, "fx": 26}
    ma_pile_IN.append(init_00)
    visites.add(init_00["coordo"])

    # --- BOUCLE PRINCIPALE ---
    while ma_pile_IN:
        # 1. TRI ET EXTRACTION
        # On trie par fx croissant pour prioriser les nœuds prometteurs
        ma_pile_IN.sort(key=lambda x: x['fx'])

        # NOTE : .pop() retire le DERNIER (le plus grand fx). 
        # Pour A*, on devrait utiliser .pop(0) pour prendre le plus PETIT fx.
        actuel = ma_pile_IN.pop(0) 
        ma_pile_OUT.append(actuel)

        x, y = actuel["coordo"]

        # 2. CONDITION D'ARRÊT : Cible atteinte
        if (x, y) == (14, 14): 
            actuel_pour_chemin = ma_pile_OUT[-1]

            # Remontée des parents pour reconstruire l'itinéraire
            while actuel_pour_chemin is not None:
                parent_cible.append(actuel_pour_chemin["coordo"])
                parent_coords = actuel_pour_chemin["parent"]
                actuel_pour_chemin = next((item for item in ma_pile_OUT if item["coordo"] == parent_coords), None)

            parent_cible.reverse() # Remise dans l'ordre Départ -> Arrivée

            # Marquage du chemin optimal sur la grille
            for c1, c2 in parent_cible:
                if (c1, c2) != (1, 1):
                    laby[c1][c2] = "*" 

            laby[14][14] = "G"

            statistique.append(len(ma_pile_OUT))
            statistique.append(len(parent_cible))
            print("\nChemin solution A* :", parent_cible)

            break # Fin de l'algorithme       

        # 3. EXPLORATION DES VOISINS
        Branchements = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]

        for c1, c2 in Branchements:
            # 4. VÉRIFICATIONS DE SÉCURITÉ
            if 0 <= c1 < 16 and 0 <= c2 < 16:
                if laby[c1][c2] != "#" and (c1, c2) not in visites:                

                    # Calcul des coûts pour A*
                    g_cost = actuel["rang"] + 1                  # Coût réel depuis le départ
                    h_cost = abs(c1 - 14) + abs(c2 - 14)          # Heuristique (Manhattan)
                    f_cost = g_cost + h_cost                     # Coût total f(n) = g(n) + h(n)

                    nouveau_noeud = {
                        "rang": g_cost,
                        "coordo": (c1, c2),
                        "parent": (x, y),
                        "hx": h_cost,
                        "fx": f_cost 
                    }                

                    ma_pile_IN.append(nouveau_noeud)
                    visites.add((c1, c2))
                    laby[c1][c2] = "p" # Marquage des zones "p"arcourues

    # --- AFFICHAGE FINAL ---
    for ligne in laby:
        print(" ".join(ligne))

    return statistique

