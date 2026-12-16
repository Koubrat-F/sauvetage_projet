import pygame
from sauvetage_projet.carte.Map import Map

pygame.init()


def test_affichage_carte():
    carte = Map()

    screen = pygame.Surface((carte.largeur, carte.hauteur))

    carte.draw(screen)

    assert screen.get_width() == carte.largeur
    assert screen.get_height() == carte.hauteur


def test_affichage_toutes_les_cases():
    carte = Map()

    screen = pygame.Surface((carte.largeur, carte.hauteur))
    carte.draw(screen)

    for i, ligne in enumerate(carte.grille_case):
        for j, case in enumerate(ligne):
            x = j * carte.taille_case
            y = i * carte.taille_case

            assert screen.get_at((x, y)) == case.image.get_at((0, 0))