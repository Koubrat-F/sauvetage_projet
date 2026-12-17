
from .CaseConnue import CaseConnue


class CarteLocale:
    # Chaque agent a sa propre carte, qu'il complète grâce à ses observations et aux messages reçus.

    def __init__(self, lignes: int, colonnes: int):
        if lignes <= 0 or colonnes <= 0:
            raise ValueError("Les dimensions doivent être positives.")

        self.lignes = lignes
        self.colonnes = colonnes

        # Au début, on crée un objet indépendant et inconnu pour chaque case.
        self.grille = [
            [CaseConnue() for colonne in range(colonnes)]
            for ligne in range(lignes)
        ]
