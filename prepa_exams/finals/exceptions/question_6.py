"""
Remplissez le corps de la fonction verifier nombre pair dans le code suivant. Vous devez tester vous-même que votre programme fonctionne en roulant le main. Testez diverses entrées et vérifiez que le message reçu a du sens.
"""

class PasUnNombreEntierException(Exception):
    pass


class PasUnNombrePairException(Exception):
    pass


def verifier_nombre_pair(nombre):
    """TODO"""
    try:
        nombre = int(nombre)
        
        if nombre % 2 != 0:
            raise PasUnNombrePairException
    except ValueError:
        raise PasUnNombreEntierException
        


if __name__ == '__main__':
    x = input("Entrez un nombre entier pair: ")
    try:
        verifier_nombre_pair(x)
    except PasUnNombreEntierException:
        print("Ce n'est pas un nombre entier!")
    except PasUnNombrePairException:
        print("Ce n'est pas un nombre pair!")
    else:
        print("Merci.")