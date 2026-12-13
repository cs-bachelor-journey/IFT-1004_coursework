"""
Module contenant la classe TicTacToe, une classe contenant les règles et les données
du Tic Tac Toe. Un programme principal effectuant le déroulement est également présent.
"""


class TicTacToe:
    def __init__(self):
        """
        Constructeur de la classe TicTacToe. Définit les 9 cases vides,
        les symboles du jeu, les dispositions menant à une victoire, et le premier joueur.
        """
        self.cases = {}
        for i in range(3):
            for j in range(3):
                self.cases[(i, j)] = " "

        self.symboles = ["X", "O"]
        self.dispositions_victoire = [
            [(0, 0), (0, 1), (0, 2)],
            [(1, 0), (1, 1), (1, 2)],
            [(2, 0), (2, 1), (2, 2)],
            [(0, 0), (1, 0), (2, 0)],
            [(0, 1), (1, 1), (2, 1)],
            [(0, 2), (1, 2), (2, 2)],
            [(0, 0), (1, 1), (2, 2)],
            [(2, 0), (1, 1), (0, 2)]
        ]
        self.joueur_index = 0

    def afficher(self):
        """
        Affiche le Tic Tac Toe en console.
        """
        print("x\\y 0   1   2")
        for i in range(3):
            print(i, end='   ')
            for j in range(3):
                print(self.cases[(i, j)], end='')
                if j < 2:
                    print(" | ", end='')
            if i < 2:
                print("\n   ---|---|---")
        print("\n")

    def coordonnees_valides(self, str_coor):
        """
        Vérifie que les coordonnées entrées par l'utilisateur en console sont valides.
        Doivent être au format x,y où x et y sont entre 0 et 2 inclusivement.

        Args:
            str_coor (str): Les coordonnées entrées par l'utilisateur

        Returns:
            bool: True si le format est respecté, False sinon.
        """
        return len(str_coor) == 3 and str_coor[1] == "," and \
               str_coor[0].isnumeric() and 0 <= int(str_coor[0]) <= 2 and \
               str_coor[2].isnumeric() and 0 <= int(str_coor[2]) <= 2

    def coordonnees_disponibles(self, coor):
        """
        Vérifie que la case aux coordonnées entrées est libre.

        Args:
            coor (tuple): Les coordonnées de la case à vérifier

        Returns:
            bool: True si la case existe et est libre, False sinon.
        """
        return coor in self.cases and self.cases[coor] == " "

    def match_nul(self):
        """
        Vérifie si toutes les cases sont remplies.

        Returns:
            bool: True si toutes les cases sont pleines, False sinon.
        """
        for symbole_case in self.cases.values():
            if symbole_case == " ":
                return False
        return True

    def calculer_victoire(self):
        """
        Vérifie s'il existe une disposition de victoire
        où tous les symboles sont les mêmes.

        Returns:
            str: Le symbole du gagnant. None si aucun gagnant.

        """
        for disposition in self.dispositions_victoire:
            n_cases = {}
            for symbole in self.symboles:
                n_cases[symbole] = 0
            for coordonnees in disposition:
                symbole = self.cases[coordonnees]
                if symbole in n_cases:
                    n_cases[symbole] = n_cases[symbole] + 1
                    if n_cases[symbole] == 3:
                        return symbole
        return None

    def jouer_un_tour(self, coordonnees):
        """
        Permet de jouer un tour lors d'un choix valide de coordonnées.
        Ajoute le symbole du joueur à la case sélectionnée puis change de joueur.

        Args:
            coordonnees (tuple): Les coordonnées de la case sélectionnée
        """
        if self.coordonnees_disponibles(coordonnees):
            self.cases[coordonnees] = self.symboles[self.joueur_index]
            self.joueur_index = (self.joueur_index + 1) % 2
        # CES DEUX LIGNES DEVRONT ÊTRE DÉCOMMENTÉES AU LABORATOIRE SUIVANT SEULEMENT
        # else:
        #     raise ValueError

    def obtenir_joueur_courant(self):
        """
        Donne le symbole du joueur à qui c'est le tour.

        Returns:
            str: Le symbole du joueur
        """
        return self.symboles[self.joueur_index]


def main():
    """
    Déroulement du jeu de Tic Tac Toe. 
    """
    tictactoe = TicTacToe()
    tictactoe.afficher()
    joueur_gagnant = None
    while not tictactoe.match_nul() and joueur_gagnant is None:
        print(f"Au tour du joueur {tictactoe.obtenir_joueur_courant()}.")
        coor = ()
        while not tictactoe.coordonnees_disponibles(coor):
            str_coor = ""
            while not tictactoe.coordonnees_valides(str_coor):
                str_coor = input("Veuillez entrer les coordonnées d'une case libre au format x,y : ")

            coor = (int(str_coor[0]), int(str_coor[2]))

        tictactoe.jouer_un_tour(coor)
        joueur_gagnant = tictactoe.calculer_victoire()
        tictactoe.afficher()

    if joueur_gagnant is None:
        print("Match nul!!!")
    else:
        print(f"Le joueur {joueur_gagnant} a remporté la partie!")


# Appel de la fonction principale
# main()