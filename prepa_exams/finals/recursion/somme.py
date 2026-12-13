def somme(liste):
    if len(liste) == 0:
        return 0
    
    return liste[0] +  somme(liste[1:])