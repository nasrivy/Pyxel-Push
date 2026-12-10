import pyxel
from levels import load_level, check_victory, restart_level, next_level


# "#" = mur
# "@" = joueur
# "$" = caisse
# "." = cible
# espace = sol

TILE_SIZE = 8

# Coordonnées (u, v) dans la banque 0
SPRITES = {
    "#": (8, 8),    # mur : carré gris
    " ": (0, 0),    # sol : fond bleu
    "@": (0, 8),    # joueur : visage
    "$": (16, 0),   # caisse : carré marron sur dégradé noir
    ".": (8, 0),    # cible : point jaune sur dégradé bleu et blanc
    "*": (24, 0),   # caisse sur une cible
    "+": (32, 0),   # joueur sur une cible
}


def draw_level(level):
    for row_index, row in enumerate(level):
        for col_index, char in enumerate(row):
            x = col_index * TILE_SIZE
            y = row_index * TILE_SIZE
            u, v = SPRITES[char]
            pyxel.blt(x, y, 0, u, v, TILE_SIZE, TILE_SIZE)


def draw_infos(niveau, hauteur, compteur):
    y = hauteur * TILE_SIZE + 4
    pyxel.text(4, y, f"Niveau {niveau}/3", 7)
    pyxel.text(4, y + 10, f"Coups : {compteur}", 7)
    pyxel.text(4, y + 20, "Fleches : deplacement", 7)
    pyxel.text(4, y + 30, "R : recommencer", 7)
    pyxel.text(4, y + 40, "F : menu", 7)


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
                    self.px, self.py = x, y
        self.dessous = " "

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


    def collision_mur(self, x, y):
        if y < 0 or y >= len(self.grid):
            return True


        if x < 0 or x >= len(self.grid[y]):
            return True


        return self.grid[y][x] == "#"

    def deplacer(self, dx, dy):
        nx = self.px + dx
        ny = self.py + dy


        if self.collision_mur(nx, ny):
            return


        case = self.grid[ny][nx]


        if case == "$" or case == "*":
            caisse_x = nx + dx
            caisse_y = ny + dy


            if self.collision_mur(caisse_x, caisse_y):
                return


            case_derriere = self.grid[caisse_y][caisse_x]


            if case_derriere == " ":
                self.grid[caisse_y][caisse_x] = "$"
            elif case_derriere == ".":
                self.grid[caisse_y][caisse_x] = "*"
            else:
                return


        self.grid[self.py][self.px] = self.dessous


        if case == "." or case == "*":
            self.dessous = "."
            self.grid[ny][nx] = "+"
        else:
            self.dessous = " "
            self.grid[ny][nx] = "@"


        self.px = nx
        self.py = ny
        self.compteur += 1
    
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


            else:
                if pyxel.btnp(pyxel.KEY_RIGHT):
                    self.deplacer(1, 0)
                elif pyxel.btnp(pyxel.KEY_LEFT):
                    self.deplacer(-1, 0)
                elif pyxel.btnp(pyxel.KEY_UP):
                    self.deplacer(0, -1)
                elif pyxel.btnp(pyxel.KEY_DOWN):
                    self.deplacer(0, 1)


                if check_victory(self.grid):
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
            pyxel.text(50, 60 + self.choix * 10, ">", 10)

        elif self.scene == "jeu":
            draw_level(self.grid)
            draw_infos(self.niveau, len(self.grid), self.compteur)

        elif self.scene == "victoire":
            pyxel.text(40, 50, "Niveau termine !", 10)
            pyxel.text(30, 65, "Entree : niveau suivant", 7)

        elif self.scene == "fin":
            pyxel.text(50, 50, "Bravo, c'est fini !", 10)
            pyxel.text(40, 65, "F : retour au menu", 7)


App()