import pygame
from sauvetage_projet.carte.Map import Map

pygame.init()


def test_creation_map():
    carte = Map()

    assert carte.ligne > 0
    assert carte.colonne > 0
    assert carte.taille_case > 0


def test_dimensions_map():
    carte = Map()

    assert carte.largeur == carte.colonne * carte.taille_case
    assert carte.hauteur == carte.ligne * carte.taille_case


def test_grille_creee():
    carte = Map()

    assert len(carte.grille_case) == carte.ligne

    for ligne in carte.grille_case:
        assert len(ligne) == carte.colonne


def test_cases_creees():
    carte = Map()

    for i, ligne in enumerate(carte.grille_case):
        for j, case in enumerate(ligne):
            assert case.ligne == i
            assert case.colonne == j
            assert case.taille == carte.taille_case


def test_draw_map():
    carte = Map()
    screen = pygame.Surface((carte.largeur, carte.hauteur))

    carte.draw(screen)

    assert screen.get_size() == (carte.largeur, carte.hauteur)