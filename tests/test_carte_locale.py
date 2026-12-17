
import pytest

from sauvetage_projet.carte.CaseConnue import (
    CaseConnue,
    FusionnerCase,
)
from sauvetage_projet.carte.CarteLocale import CarteLocale
from sauvetage_projet.carte.Terrain import Terrain


def test_initialisation():
    carte = CarteLocale(3, 5)

    assert len(carte.grille) == 3

    for ligne in carte.grille:
        assert len(ligne) == 5

        for case in ligne:
            assert case.terrain is None
            assert case.tick == -1


def test_dimensions_invalides():
    with pytest.raises(ValueError):
        CarteLocale(0, 5)

    with pytest.raises(ValueError):
        CarteLocale(3, -1)


def test_fusion_case_inconnue():
    locale = CaseConnue()
    recue = CaseConnue(Terrain.ROUTE, 5)

    resultat, statut = FusionnerCase(locale, recue)

    assert resultat.terrain == Terrain.ROUTE
    assert resultat.tick == 5
    assert statut == "MODIFIE"
    assert resultat is not recue


def test_information_inconnue():
    locale = CaseConnue(Terrain.ROUTE, 5)
    recue = CaseConnue()

    resultat, statut = FusionnerCase(locale, recue)

    assert resultat.terrain == Terrain.ROUTE
    assert resultat.tick == 5
    assert statut == "INCHANGE"


def test_observation_recente():
    locale = CaseConnue(Terrain.ROUTE, 3)
    recue = CaseConnue(Terrain.FEUX, 5)

    resultat, statut = FusionnerCase(locale, recue)

    assert resultat.terrain == Terrain.FEUX
    assert resultat.tick == 5
    assert statut == "MODIFIE"


def test_observation_ancienne():
    locale = CaseConnue(Terrain.FEUX, 5)
    recue = CaseConnue(Terrain.ROUTE, 3)

    resultat, statut = FusionnerCase(locale, recue)

    assert resultat.terrain == Terrain.FEUX
    assert resultat.tick == 5
    assert statut == "INCHANGE"


def test_observation_identique():
    locale = CaseConnue(Terrain.ROUTE, 5)
    recue = CaseConnue(Terrain.ROUTE, 5)

    resultat, statut = FusionnerCase(locale, recue)

    assert resultat.terrain == Terrain.ROUTE
    assert resultat.tick == 5
    assert statut == "INCHANGE"


def test_conflit():
    locale = CaseConnue(Terrain.ROUTE, 5)
    recue = CaseConnue(Terrain.FEUX, 5)

    resultat, statut = FusionnerCase(locale, recue)

    assert resultat.terrain == Terrain.ROUTE
    assert resultat.tick == 5
    assert statut == "CONFLIT"


