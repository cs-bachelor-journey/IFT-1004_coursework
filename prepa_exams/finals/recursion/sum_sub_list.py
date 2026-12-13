def somme(liste):
    
    result = 0
    
    for element in liste:
        if isinstance(element, liste):
            result += somme(element)
        else:
            result += element
    
    return result