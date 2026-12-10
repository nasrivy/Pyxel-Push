# Pyxel-Push


## Présentation du projet

Pyxel Push est un jeu de réflexion inspiré du Sokoban.

Le but du jeu est de déplacer des caisses pour les placer
sur des cibles. Le jeu comporte trois niveaux.

## Outils utilisés

 - Python : programmation du jeu.
 - Pyxel : création et affichage du jeu.
 - VS Code : écriture du code.
 - Git et GitHub : gestion du code et travail en équipe.

## Installation

Il faut avoir Python et Git installés sur son ordinateur.

Pour récupérer le projet :

```bash
git clone https://github.com/nasrivy/Pyxel-Push.git
cd Pyxel-Push
```

Pour installer Pyxel :

```bash
python3 -m pip install pyxel
```

Pour lancer le jeu :

```bash
python3 main.py
```

Sur Windows, on peut utiliser `python` à la place de `python3`.

## Règles du jeu

- Le joueur ne peut pas traverser les murs.
- Il peut pousser une seule caisse à la fois.
- Il ne peut pas tirer les caisses.
- Chaque déplacement réussi compte comme un coup.
- Pour terminer un niveau, toutes les cibles doivent
  être occupées par des caisses.

## Commandes

| Touche | Action |
|--------|--------|
| Flèche haut | Aller vers le haut |
| Flèche bas | Aller vers le bas |
| Flèche gauche | Aller vers la gauche |
| Flèche droite | Aller vers la droite |
| R | Recommencer le niveau |
| F | Retourner au menu |
| Entrée | Valider ou passer au niveau suivant |
| Échap | Quitter le jeu |

## Les niveaux

Les 3 niveaux sont enregistrés dans des fichiers txt.
Chaque caractère représente un élément du jeu :

| Symbole | Élément |
|---------|---------|
| `#`     | Mur     |
| Espace  | Sol     |
| `@`     | Joueur  |
| `$`     | Caisse  |
| `.`     | Cible   |
| `*`     | Caisse sur une cible |
| `+`     | Joueur sur une cible |

Exemple du premier niveau:

```text
############
#@   #######
##   $   .##
############
```

Quand on charge un niveau, on transforme le contenu
du fichier txt en une liste de listes.

On utilise `grid[y][x]` pour accéder à une case,
 `y` pour la ligne et `x` pour la colonne.

Quand le joueur ou une caisse se déplace, on modifie
les caractères directement dans la grille.

Chaque case est affichée avec un sprite de 8 × 8 pixels.
La taille des cases est définie par la constante `TILE_SIZE`.

## Structure du projet

- `main.py` : fonctionnement et affichage du jeu.
- `levels.py` : gestion des niveaux et de la victoire.
- `mygame.pyxres` : sprites du jeu.
- `README.md` : présentation du projet.
- `levels/` : dossier contenant les trois niveaux.
    - `level1.txt`
    - `level2.txt`
    - `level3.txt`


## Fonctionnement du jeu

- `update()` : gère les touches du clavier et les actions du joueur.
- `draw()` : affiche la grille , les sprites,
  les informations et les différents écrans.

## Répartition

- Salsabil Belgacem : création et gestion des niveaux,
  chargement des fichiers, vérification de la victoire,
  redémarrage et passage au niveau suivant.

- Nasri Issa : création des sprites, menu,
  affichage du jeu et écrans de victoire et de fin.

- Armia Mnemoi : déplacements, collisions,
  poussée des caisses et compteur de coups.

---

Bachelor 1 Informatique — La Plateforme

Année 2026-2027