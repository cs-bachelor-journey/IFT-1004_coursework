"""
Programmez une fonction récursive nombre_elements qui prend en argument une liste et un élément, et qui retourne le nombre de fois que cet élément est dans la
liste.
"""

def nombre_elements(liste, elem):
    if len(liste) == 0:
        return 0
    
    if liste[0] == elem:
        return 1 + nombre_elements(liste[1:], elem)
    else:
        return 0 + nombre_elements(liste[1:], elem)