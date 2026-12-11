"""
Remplissez le corps de la fonction valider_date dans le code suivant. Assurezvous que les tests unitaires fournis passent.
"""

class PasUnMoisValideException(Exception):
    pass


class PasUnJourValideException(Exception):
    pass


def valider_date(mois, jour):
    """
    TODO
    Vous pouvez assumer que les arguments reçus sont des entiers!
    """
    
    if mois < 1 or mois > 12:
        raise PasUnMoisValideException
    
    if jour < 1 or jour > 31:
        raise PasUnJourValideException


if __name__ == '__main__':
    try:
        valider_date(3, 24)
    except:
        assert False

    try:
        valider_date(13, 10)
        assert False
    except PasUnMoisValideException:
        pass

    try:
        valider_date(6, 34)
        assert False
    except PasUnJourValideException:
        pass