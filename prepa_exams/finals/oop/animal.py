class Animal:
    def __init__(self):
        pass
    
    def nombre_de_pattes(self):
        return 0
    

class Chien(Animal):
    def __init__(self, couleur):
        super().__init__()
        self.couleur = couleur
        self.n_pattes = 4
    
    def nombre_de_pattes(self):
        return self.n_pattes
    
class CheinBrun(Chien):
    def __init__(self):
        super().__init__("brun")

a = Animal()
c =Chien("noir")
c.n_pattes = 3
cb =CheinBrun()

print(a.couleur)                # ERREUR
print(a.n_pattes)               # ERREUR
print(c.couleur)                # noir
print(c.nombre_de_pattes())     # 3
print(cb.couleur)               # brun
print(cb.n_pattes())            # ERREUR
print(cb.nombre_de_pattes())    # 4