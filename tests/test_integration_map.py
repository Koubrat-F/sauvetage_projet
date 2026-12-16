from sauvetage_projet.carte.Map import Map
from sauvetage_projet.carte.Case import Case
from sauvetage_projet.carte.Terrain import Terrain


def test_integration_map_case():
    carte = Map()

    for ligne in carte.grille_case:
        for case in ligne:
            assert isinstance(case, Case)


def test_integration_case_terrain():
    carte = Map()

    for ligne in carte.grille_case:
        for case in ligne:
            assert isinstance(case.terrain, Terrain)


def test_integration_images():
    carte = Map()

    for ligne in carte.grille_case:
        for case in ligne:
            assert case.image is not None
            assert case.image.get_size() == (
                carte.taille_case,
                carte.taille_case
            )