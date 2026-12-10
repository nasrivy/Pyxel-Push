import pyxel
from levels import load_level, check_victory, restart_level, next_level


# "#" = mur
# "@" = joueur
# "$" = caisse
# "." = cible
# espace = sol


# Coordonnées (u, v) dans la banque 0
SPRITES = {
    "#": (8, 8),   # mur : carré gris
    " ": (0, 0),   # sol : fond bleu
    "@": (0, 8),   # joueur : visage
    "$": (16, 0),   # caisse : carré marron sur dégradé noir
    ".": (8, 0),   # cible : point jaune sur dégradé bleu et blanc
    "*": (24, 0), # caisse sur une cible
    "+": (32, 0), # joueur sur une cible
}

def draw_level(level):
    for row_index, row in enumerate(level):        # y : la ligne
        for col_index, char in enumerate(row):     # x : la colonne
            x = col_index * 8
            y = row_index * 8
            u, v = SPRITES[char]
            pyxel.blt(x, y, 0, u, v, 8, 8)

def draw_niveau(niveau, hauteur):
    pyxel.text(4, hauteur * 8 + 4, f"Niveau {niveau}", 7)




class App:
    def __init__(self):
        pyxel.init(160, 120, title="Pyxel Push")
        pyxel.load("mygame.pyxres")
        self.scene = "menu"
        self.choix = 0
        self.niveau = 1
        self.grid = load_level(self.niveau)
        self.compteur = 0
        self.find_player()
        pyxel.run(self.update, self.draw)


    def find_player(self):
        for y, row in enumerate(self.grid):
            for x, char in enumerate(row):
                if char == "@":
                    self.px = x
                    self.py = y
                    self.dessous = " "
                elif char == "+":
                    self.px = x
                    self.py = y
                    self.dessous = "."

    def reset_level(self):
        self.grid = restart_level(self.niveau)
        self.compteur = 0
        self.find_player()

    def change_level(self):
        suivant = next_level(self.niveau)

        if suivant is None:
            self.scene = "fin"
        else:
            self.niveau = suivant
            self.reset_level()
            self.scene = "jeu"

    def update(self):
        if self.scene == "menu":
            if pyxel.btnp(pyxel.KEY_DOWN):
                self.choix = (self.choix + 1) % 2
            if pyxel.btnp(pyxel.KEY_UP):
                self.choix = (self.choix - 1) % 2
            if pyxel.btnp(pyxel.KEY_RETURN):
                if self.choix == 0:
                    self.scene = "jeu"
                else:
                    pyxel.quit()

        elif self.scene == "jeu":
            if pyxel.btnp(pyxel.KEY_F):
                self.scene = "menu"

            elif pyxel.btnp(pyxel.KEY_R):
                self.reset_level()

                

            elif check_victory(self.grid):
                self.scene = "victoire"

        elif self.scene == "victoire":
            if pyxel.btnp(pyxel.KEY_RETURN):
                self.change_level()

        elif self.scene == "fin":
            if pyxel.btnp(pyxel.KEY_F):
                self.niveau = 1
                self.reset_level()
                self.scene = "menu"

    def draw(self):
        pyxel.cls(0)

        if self.scene == "menu":
            pyxel.text(55, 41, "Pyxel Push", 5)
            pyxel.text(60, 60, "Jouer", 7)
            pyxel.text(60, 70, "Quitter", 7)

            # petit curseur jaune a coté
            pyxel.text(50, 60 + self.choix * 10, ">", 10)

        elif self.scene == "jeu":
            draw_level(self.grid)
            draw_niveau(self.niveau, len(self.grid))

        elif self.scene == "victoire":
            pyxel.cls(0)
            pyxel.text(40, 50, "Niveau termine !", 10)
            pyxel.text(30, 65, "Entree : niveau suivant", 7)

        elif self.scene == "fin":
            pyxel.cls(0)
            pyxel.text(50, 50, "Bravo, c'est fini !", 10)
            pyxel.text(40, 65, "F : retour au menu", 7)

        

App()