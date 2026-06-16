import time
from Partie1 import ues, list_adj

# ==========================================
# PARTIE 2 : ALGORITHMES DE COLORATION
# ==========================================

def algorithme_welsh_powell(ues, list_adj):
    """
    Implémentation de l'algorithme de Welsh-Powell.
    """
    n = len(ues)
    sommets_degres = [(i, len(list_adj[i])) for i in range(n)]
    sommets_tries = sorted(sommets_degres, key=lambda x: x[1], reverse=True)
   
    couleurs_attribuees = {i: -1 for i in range(n)}
    couleur_actuelle = 0
   
    for i, _ in sommets_tries:
        if couleurs_attribuees[i] == -1:
            couleurs_attribuees[i] = couleur_actuelle
           
            for j, _ in sommets_tries:
                if couleurs_attribuees[j] == -1:
                    conflit = False
                    for voisin in list_adj[j]:
                        if couleurs_attribuees[voisin] == couleur_actuelle:
                            conflit = True
                            break
                    if not conflit:
                        couleurs_attribuees[j] = couleur_actuelle
            couleur_actuelle += 1
           
    return couleurs_attribuees, couleur_actuelle


def algorithme_dsatur(ues, list_adj):
    """
    Implémentation de l'algorithme DSATUR.
    """
    n = len(ues)
    couleurs_attribuees = {i: -1 for i in range(n)}
   
    for _ in range(n):
        meilleur_sommet = -1
        max_saturation = -1
        max_degre_initial = -1
       
        for i in range(n):
            if couleurs_attribuees[i] == -1:
                couleurs_voisins = set()
                for voisin in list_adj[i]:
                    if couleurs_attribuees[voisin] != -1:
                        couleurs_voisins.add(couleurs_attribuees[voisin])
                dsat = len(couleurs_voisins)
                degre_initial = len(list_adj[i])
               
                if (dsat > max_saturation) or (dsat == max_saturation and degre_initial > max_degre_initial):
                    max_saturation = dsat
                    max_degre_initial = degre_initial
                    meilleur_sommet = i
                   
        couleur_proposee = 0
        while True:
            conflit = False
            for voisin in list_adj[meilleur_sommet]:
                if couleurs_attribuees[voisin] == couleur_proposee:
                    conflit = True
                    break
            if not conflit:
                couleurs_attribuees[meilleur_sommet] = couleur_proposee
                break
            couleur_proposee += 1

    nb_couleurs_total = max(couleurs_attribuees.values()) + 1
    return couleurs_attribuees, nb_couleurs_total


# ==========================================
# ZONE DE TEST & COMPARAISON
# ==========================================
if __name__ == "__main__":
    print("\n" + "="*50)
    print("        COMPARAISON DES ALGOS DE COLORATION")
    print("="*50)
   
    # TEST WELSH-POWELL
    start_wp = time.time()
    res_wp, nb_cr_wp = algorithme_welsh_powell(ues, list_adj)
    end_wp = time.time()
   
    print(f"\n[Welsh-Powell] : {nb_cr_wp} créneaux horaires trouvés.")
    print(f"[Welsh-Powell] : Temps d'exécution = {(end_wp - start_wp)*1000:.4f} ms")
   
    # TEST DSATUR
    start_dsat = time.time()
    res_dsat, nb_cr_dsat = algorithme_dsatur(ues, list_adj)
    end_dsat = time.time()
   
    print(f"\n[DSATUR]       : {nb_cr_dsat} créneaux horaires trouvés.")
    print(f"[DSATUR]       : Temps d'exécution = {(end_dsat - start_dsat)*1000:.4f} ms")
   
    # AFFICHAGE DU PLANNING
    print("\n" + "-"*40)
    print("    PLANNING DES CRÉNEAUX (BASE : DSATUR)")
    print("-"*40)
    for i, couleur in res_dsat.items():
        print(f"UE {ues[i].code:<10} ---> Créneau Horaire / Couleur : {couleur + 1}")