"""
Programmez une fonction récursive compter qui prend en argument une
liste, et qui retourne le nombre d’éléments dans la liste.
"""

def compter(liste):
    if len(liste) == 0:
        return 0

    return 1 + compter(list[1:])