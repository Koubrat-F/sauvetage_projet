from sauvetage_projet.agent.agent_abstrait import Agent
from sauvetage_projet.carte.Terrain import Terrain

class Eclaireur(Agent):
    CASES_DEPLACEMENT_POSSIBLE = {
        Terrain.FEUX : True, 
        Terrain.IMMEUBLE : True, 
        Terrain.ROUTE : True,
        # True pour toutes les autres future cases puisque c'est l'éclaireur
        }
    VITESSE_MAX = 6
