"""
Retravaillez le main de manière à rendre ce code plus robuste. En d’autres termes, peu importe les chaînes de caractère que l’utilisateur entre, votre programme ne doit pas lui afficher une erreur, mais plutôt un message lui indiquant que son entrée est invalide.

De plus, vous devez afficher un message pertinent selon le problème détecté. Deux types de problèmes sont possibles, à vous d’y penser!

- when denominateur is zero
- when numerateur or denominateur is a string 
"""

def division(numerateur, denominateur):
    
    return float(numerateur) / float(denominateur)


if __name__ == '__main__':
    x = input("Entrez un numérateur: ")
    y = input("Entrez un dénominateur: ")

    try:

        z = division(x, y)
        print("La division de {} par {} est: {}".format(x, y, z))
    except ZeroDivisionError:
        print("The denominator must not be zero")
    except ValueError:
        print("Division operation is done between numbers.")
    