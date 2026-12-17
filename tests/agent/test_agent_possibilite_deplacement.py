from sauvetage_projet.agent.agent_abstrait import Agent
from sauvetage_projet.agent.agent_medecin import Medecin
from sauvetage_projet.agent.agent_eclaireur import Eclaireur
from sauvetage_projet.agent.agent_secouriste import Secouriste
from sauvetage_projet.carte.Terrain import Terrain

def test_medecin_refuse_immeuble():
    m = Medecin(ligne=0, colonne=0, pv=10, energie=10)
    assert m.possibilite_de_deplacement(Terrain.IMMEUBLE) is False

def test_eclaireur_accepte_tout():
    e = Eclaireur(ligne=0, colonne=0, pv=10, energie=10)
    for terrain in Terrain:
        assert e.possibilite_de_deplacement(terrain) is True