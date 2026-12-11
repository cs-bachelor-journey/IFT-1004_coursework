"""
Écrivez le code de la fonction est_dans_l_intervalle, qui prend en entrée un nombre et retourne vrai s’il est dans l’intervalle [10, 20]. Vous n’avez pas le droit de vérifier vous-même s’il est plus grand ou plus petit que les bornes de l’intervalle, vous devez absolument référer à la fonction valider_dans_l_intervalle. Remplissez le corps de la fonction pour faire fonctionner le main dans le code suivant.

Remplissez le corps de la fonction pour faire fonctionner le code suivant. Exécutez le main et testez diverses valeurs pour être certain que votre code fonctionne.
"""

def valider_dans_l_intervalle(x):
    if x < 10 or x > 20:
        raise ValueError

def est_dans_l_intervalle(x):
    """TODO"""
    try:
        valider_dans_l_intervalle(x)
        return True
    except ValueError:
        print("The value must be between 10 and 20 inclusively")

if __name__ == '__main__':
    x = int(input("Entrez un nombre: "))
    print(est_dans_l_intervalle(x))