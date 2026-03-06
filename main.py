#!/usr/bin/env python
# coding: utf-8

# In[12]:


import time
import copy
import maze
import bfs
import dfs
import astar

# 1. Génération d'UNE SEULE grille commune pour les tests
grille_commune = maze.mom_labyrinthe_accessible(16)

# 2. Liste pour stocker les résultats pour le tableau
resultats = []

# 3. Configuration des tests (Nom, Module, Fonction)
tests = [
    ("BFS", bfs, "ma_solution_BFS"),
    ("DFS", dfs, "ma_solution_DFS"),
    ("A*", astar, "ma_solution_Astar")
]

# 4. Exécution et mesure
for nom, module, fonction_nom in tests:
    # On fait une copie profonde pour que l'algo ne voit pas les traces (*) du précédent
    grille_test = copy.deepcopy(grille_commune)
    fonction = getattr(module, fonction_nom)

    debut = time.perf_counter()
    stats = fonction(grille_test) # On suppose que stats = [noeuds_visites, longueur_chemin]
    fin = time.perf_counter()

    temps = fin - debut
    resultats.append([nom, temps, stats[0], stats[1]])

# 5. AFFICHAGE DU TABLEAU RÉCAPITULATIF
print("\n" + "="*70)
print(f"{'ALGORITHME':<15} | {'TEMPS (s)':<12} | {'NŒUDS VISITES':<15} | {'LONGUEUR'}")
print("-" * 70)

for res in resultats:
    nom, tps, nodes, length = res
    print(f"{nom:<15} | {tps:<12.6f} | {nodes:<15} | {length}")

print("="*70)



