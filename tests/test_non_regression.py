from sauvetage_projet.carte.Map import Map
from sauvetage_projet.carte.Terrain import Terrain


def test_non_regression_dimensions():
    carte = Map()

    assert carte.largeur == carte.colonne * carte.taille_case
    assert carte.hauteur == carte.ligne * carte.taille_case


def test_non_regression_terrains():
    carte = Map()

    terrains_valides = list(Terrain)

    for ligne in carte.grille_case:
        for case in ligne:
            assert case.terrain in terrains_valides


def test_non_regression_grille():
    carte = Map()

    assert len(carte.grille_case) == carte.ligne

    for ligne in carte.grille_case:
        assert len(ligne) == carte.colonne