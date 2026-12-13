class Humain():
    def __init__(self, nom):
        self.nom = nom
        self.age = 0
    
    def anniversaire(self):
        self.age = self.age + 1

humain_1 = Humain('Paul')
humain_2 = Humain('Marie')
humain_3 = Humain('Charlie')
humain_4 = humain_3
humain_3 = humain_2

humain_4.anniversaire()

"""
Donnez les valeurs des variables membres des objets référés par les variables humain_1,
humain_2, humain_3 et humain_4 après l’exécution de ce code. Expliquez pourquoi ces valeurs sont observées.

# humain_1 réfère à l'objet initialisé par l'expression Humain('Paul '). (Ligne 1)
humain_1.nom == "Paul"
humain_1.age == 0 # L'attribut «age» est initialisé à 0 par le constructeur
# humain_2 réfère à l'objet initialisé par l'expression Humain('Marie '). (Ligne 2)
humain_2.nom == "Marie"
humain_2.age == 0 # L'attribut «age» est initialisé à 0 par le constructeur
# humain_3 réfère au même objet que humain_2 ,
# à cause de l'affectation humain_3 = humain_2 (Ligne 5)
humain_3.nom == "Marie"
humain_3.age == 0
# L'affectation humain_4 = humain_3 (Ligne 4) fait en sorte que humain_4 réfère
# au même objet que humain_3 à sa première affectation (Ligne 3).
humain_4.nom == "Charlie"
humain_4.age == 1 # L'attribut «age» est incrémenté lors de l'appel à la
# méthode «anniversaire» (dernière ligne du code).
"""