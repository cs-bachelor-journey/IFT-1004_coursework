"""
Considérez la classe Ecran définie ci-dessous, qui représente
un écran d’ordinateur. Un écran est composé d’une matrice de pixels, dont les couleurs sont
modifiées pour afficher des informations à l’écran.
Dans la classe Ecran, nous représentons cette matrice de pixels par un dictionnaire dont les
clés sont des tuples (x, y) où x est la ligne et y est la colonne. Un couple (x, y) absent du
dictionnaire représente un pixel qui est éteint. Un couple (x, y) présent dans le dictionnaire
aura comme valeur une chaîne de caractères représentant sa couleur.
"""

class Ecran:
    """Écran d'ordinateur , composé de pixels.
    
    Attributes:
        n_lignes (int): Le nombre de lignes de l'écran.
        n_colonnes (int): Le nombre de colonnes de l'écran.
        pixels (dict): Un dictionnaire de pixels , dont les clés sont des tuples (ligne, colonne) et les valeurs sont une couleur , représentée par une chaîne de caractères.
    """
    
    def __init__(self, n_lignes, n_colonnes):
        """Constructeur de la classe. Initialise le nombre de lignes et colonnes aux valeurs reçues , et le dictionnaire de pixels à un dictionnaire vide (tous les pixels sont éteints).
        """
        self.n_lignes = n_lignes
        self.n_colones = n_colonnes
        self.pixels =  {}
    
    def allumer(self, ligne, colonne, couleur):
        """Allume le pixel en position (ligne , colonne) avec la couleur reçue en argument.
        """
        
        self.pixels[(ligne, colonne)] = couleur
    
    def eteindre(self, ligne, colonne):
        """Éteint le pixel en position (ligne , colonne).
        """
        del self.pixels[(ligne, colonne)]
    
    def frequence_couleurs(self):
        """Retourne un dictionnaire contenant la fréquence de chaque couleur. La clé est la couleur (str), et la valeur est le nombre d'occurences de pixels de cette couleur.Voir l'exemple d'utilisation dans l'énoncé.
        """
        
        frequences = {}
        
        for couleur in self.pixels.values():
            if couleur not in frequences:
                frequences[couleur] = 1
            else: 
                frequences[couleur] += 1
        
        return frequences

e = Ecran(1920, 1080)
print(e.frequence_couleurs())

e.allumer(10, 11, "blanc")
e.allumer(10, 12, "rouge")
e.allumer(10, 13, "rouge")

print(e.frequence_couleurs())

e.eteindre(10, 11)
print(e.frequence_couleurs())
