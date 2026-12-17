from sauvetage_projet.agent.agent_abstrait import Agent
from sauvetage_projet.carte.Terrain import Terrain

class Secouriste(Agent):
    CASES_DEPLACEMENT_POSSIBLE = {
        Terrain.FEUX : True, 
        Terrain.IMMEUBLE : False, 
        Terrain.ROUTE : True,
        # à rajouter les autres terrains 
        }
    VITESSE_MAX = 2
