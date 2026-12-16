import pygame
import pytest

from sauvetage_projet.carte.Case import Case
from sauvetage_projet.carte.Terrain import Terrain

pygame.init()


def test_creation_case():

    case = Case(2, 3, Terrain.ROUTE, 40)

    assert case.ligne == 2
    assert case.colonne == 3
    assert case.terrain == Terrain.ROUTE
    assert case.taille == 40


def test_taille_image():

    case = Case(0, 0, Terrain.ROUTE, 40)

    assert case.image.get_size() == (40, 40)


def test_image_chargee():

    case = Case(0, 0, Terrain.FEUX, 40)

    assert case.image is not None

def test_draw():
    case = Case(2, 3, Terrain.ROUTE, 40)

    screen = pygame.Surface((400, 400))

    case.draw(screen)

    assert screen.get_at((120, 80)) == case.image.get_at((0, 0))