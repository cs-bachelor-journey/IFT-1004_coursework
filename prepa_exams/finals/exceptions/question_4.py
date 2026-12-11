"""
Question 4
Remplissez le corps de la fonction multiplier_nombre_par_10 dans le code suivant. Assurez-vous que les tests unitaires fournis passent.
"""

def multiplier_nombre_par_10(nombre):
    """
    TODO
    Attention, nombre n'est pas garanti d'être un entier ou un réel
    """
    
    # try:
    #     int(nombre)
    #     return nombre * 10
    # except:
    #     raise ValueError
    # return int(nombre) * 10
    
    if isinstance(nombre, int):
        return nombre * 10
    else:
        raise ValueError
    
    


if __name__ == '__main__':
    assert multiplier_nombre_par_10(1) == 10
    assert multiplier_nombre_par_10(2) == 20

    try:
        multiplier_nombre_par_10("_")
        assert False
    except ValueError:
        pass
    except:
        assert False