from tkinter import Tk, Button, Label

class MiniCalculatrice(Tk):
    def __init__(self):
        super ().__init__()
        self.bouton_plus = Button(self, text="Aditionner", command=self.adition)
        self.bouton_moins = Button(self, text="Soustraire", command=self.soustraction)
        self.etiquette_valeur = Label(self, text="0")
        self.bouton_plus.grid()
        self.bouton_moins.grid()
        self.etiquette_valeur.grid()
        self.valeur = 0
        
    def adition(self):
        self.valeur += 1
        self.etiquette_valeur["text"] = str(self.valeur)
        
    def soustraction(self):
        self.valeur -= 1
        self.etiquette_valeur["text"] = str(self.valeur)
        
fenetre = MiniCalculatrice()
fenetre.mainloop()