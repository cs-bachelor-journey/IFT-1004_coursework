"""
Ce module contient les classes permettant de jouer au tic tac toe dans
une interface graphique.
"""

from tkinter import Tk, Canvas, Label, ALL, messagebox

from tictactoe import TicTacToe

# Donne la dimension d'une case du jeu.
PIXEL_PAR_CASE = 50


class CanvasTictactoe(Canvas):
    def __init__(self, parent, tictactoe):
        """
        Constructeur de la classe CanvasTictactoe.

        Args:
            parent (Tk): La fenêtre dans laquelle se place le canvas.
            tictactoe (TicTacToe): L'instance de la partie de tic tac toe
        """
        self.width = 3 * PIXEL_PAR_CASE
        self.height = 3 * PIXEL_PAR_CASE
        super().__init__(parent, width=self.width, height=self.height)
        self.tictactoe = tictactoe
        self.bind("<Button-1>", self.selectionner_case)

    def selectionner_case(self, event):
        """
        Permet de jouer un tour à partir d'un clic de souris.

        Args:
            event (tkinter.event): Le clic de souris
        """
        x, y = event.x, event.y
        if x >= self.height or y >= self.width:
            return
        coordonnees = (x // PIXEL_PAR_CASE, y // PIXEL_PAR_CASE)
        self.master.jouer_suite_au_clic(coordonnees)

    def dessiner_canvas(self):
        """
        Permet de redessiner le jeu après une modification.
        """
        self.delete(ALL)
        self.dessiner_jeu()
        self.dessiner_symboles()

    def dessiner_jeu(self):
        """
        Dessine les quatre grands traits distinctifs du jeu de Tic Tac Toe.
        """
        self.create_line(PIXEL_PAR_CASE, 0, PIXEL_PAR_CASE, 3 * PIXEL_PAR_CASE)
        self.create_line(2 * PIXEL_PAR_CASE, 0, 2 * PIXEL_PAR_CASE, 3 * PIXEL_PAR_CASE)
        self.create_line(0, PIXEL_PAR_CASE, 3 * PIXEL_PAR_CASE, PIXEL_PAR_CASE)
        self.create_line(0, 2 * PIXEL_PAR_CASE, 3 * PIXEL_PAR_CASE, 2 * PIXEL_PAR_CASE)

    def dessiner_symboles(self):
        """
        Dessine les symboles X et O dans les différentes cases.
        """
        for coordonnees, symbole in self.tictactoe.cases.items():
            haut = (coordonnees[0] + 0.2) * PIXEL_PAR_CASE
            bas = (coordonnees[0] + 0.8) * PIXEL_PAR_CASE
            gauche = (coordonnees[1] + 0.2) * PIXEL_PAR_CASE
            droite = (coordonnees[1] + 0.8) * PIXEL_PAR_CASE
            if symbole == "X":
                self.create_line(haut, gauche, bas, droite)
                self.create_line(haut, droite, bas, gauche)
            if symbole == "O":
                self.create_oval(haut, gauche, bas, droite)


class InterfaceTictactoe(Tk):
    def __init__(self):
        """
        Constructeur de la classe InterfaceTictactoe.
        """
        super().__init__()
        self.title("Tic-Tac-Toe")
        self.tictactoe = TicTacToe()
        self.canvas_tictactoe = CanvasTictactoe(self, self.tictactoe)
        self.canvas_tictactoe.grid(row=0, column=0)
        self.label_joueur = Label(self)
        self.label_joueur.grid(row=1, column=0)
        self.mettre_a_jour_affichage()

    def mettre_a_jour_affichage(self):
        """
        Active le redessinage du canvas et met à jour le label.
        """
        self.label_joueur["text"] = f"Tour du joueur {self.tictactoe.obtenir_joueur_courant()}"
        self.canvas_tictactoe.dessiner_canvas()

    def jouer_suite_au_clic(self, coordonnees):
        """
        Permet de jouer un tour suite à un clic.

        Args:
            coordonnees (tuple): Les coordonnées de la case cliquée.
        """
        self.tictactoe.jouer_un_tour(coordonnees)
        self.mettre_a_jour_affichage()
        self.verifier_fin()

    def verifier_fin(self):
        """
        Si la partie est terminée, i.e. qu'il y a un gagnant ou un match nul, affiche un message
        en conséquence et détruit la fenêtre.
        """
        joueur_gagnant = self.tictactoe.calculer_victoire()
        if joueur_gagnant is not None:
            messagebox.showinfo("Fin de la partie", f"Le joueur {joueur_gagnant} remporte la partie!")
            self.quit()
        elif self.tictactoe.match_nul():
            messagebox.showinfo("Fin de la partie", "Match nul!")
            self.quit()


def main():
    fenetre = InterfaceTictactoe()
    fenetre.mainloop()


# Appel de la fonction principale
main()