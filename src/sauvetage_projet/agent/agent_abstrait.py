from abc import ABC, abstractmethod

class Agent(ABC):
    # Constante redéfinies dans chaque sous classes
    CASES_DEPLACEMENT_POSSIBLE = {} # {type de case : False (donc il ne peut pas se déplacer dessus ou par dessus)}
    VITESSE_MAX = 1 # Le nombre de case qu'un agent peut se déplacer en 1 action

    def __init__(self, ligne, colonne, pv, energie):
        self.ligne = ligne
        self.colonne = colonne
        self.pv = pv
        self.energie = energie

    # Le simulateur regardera de son côté si le déplacement est possible pour la case spécifique
    def possibilite_de_deplacement(self, type_case): 
        return self.CASES_DEPLACEMENT_POSSIBLE.get(type_case, False) # Si le type_case n'est pas dans le dictionnaire alors la valeur par défaut est False

    # L'agent met à jour son état après déplacement
    def appliquer_deplacement(self, ligne, colonne, cout):
        self.ligne = ligne
        self.colonne = colonne
        self.energie -= cout