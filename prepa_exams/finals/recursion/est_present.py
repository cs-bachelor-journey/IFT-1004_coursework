"""
une fonction récursive est_present(liste, element)
qui vérifie si un élément est présent dans une liste.
"""
def est_present(liste, element):
    # Cas de base #1: "liste vide".
    if len(liste) == 0:
        return False
    
    # Cas de base #2: On a trouvé l'élément.
    if liste[0] == element:
        return True
    
    # Appel récursif et retour de valeur
    return est_present(liste[1:], element)


assert est_present([4, 5, 1, 7, 9], 4)
assert not est_present([4, 5, 1, 7, 9], 6)
assert not est_present([], 6)
assert est_present(["un", "deux", "trois", "dix"], "deux")
assert est_present([(1,2,3)], (1,2,3))