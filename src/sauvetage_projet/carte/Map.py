from carte.Case import Case
import json
import pygame
from pathlib import Path 
from carte.Terrain import Terrain
PROJECT_DIR= Path(__file__).resolve().parent.parent
MAP_FILE= PROJECT_DIR / "config"/"map.json"
class Map:
    def __init__(self):
        with open(MAP_FILE , "r", encoding="utf-8")as fichier:
            donnees = json.load(fichier)
        dimensions = donnees["dimensions"]
        self.ligne = dimensions["lignes"]
        self.colonne= dimensions["colonnes"]
        self.taille_case=dimensions["taille_case"]

        self.largeur= self.colonne* self.taille_case
        self.hauteur=self.ligne* self.taille_case
        grille=donnees["grille"]
        self.grille_case=[]
        for i, ligne in enumerate(grille):
            ligne_case=[]
            for j, terrain in enumerate(ligne):
                case = Case(i,j,Terrain[terrain],self.taille_case)
                ligne_case.append(case)
            self.grille_case.append(ligne_case)
    
    def draw (self, screen):
        for ligne in self.grille_case:
            for case in ligne:
                case.draw(screen)

