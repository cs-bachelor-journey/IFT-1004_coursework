class Client:
    
    def __init__(self, numero, nom):
        self.numero = numero
        self.nom = nom
        self.solde = 0
    
    def modfier_solde(self, new_solde):
        
        if new_solde < 0:
            raise ValueError("Le nouveau solde doit être positif")
        self.solde += new_solde
