import pygame
from pathlib import Path 
from carte.Terrain import Terrain
PROJECT_DIR= Path(__file__).resolve().parent.parent
ASSET_DIR= PROJECT_DIR / "assets"
class Case :
    
    def  __init__ (self,ligne,colonne,terrain,taille ):
        self.ligne=ligne
        self.colonne=colonne
        self.terrain=terrain
        self.taille=taille
        
        images = {
            Terrain.IMMEUBLE : ASSET_DIR / "immeuble_dessin.jpg",
            Terrain.FEUX : ASSET_DIR / "feux.jpg",
            Terrain.ROUTE : ASSET_DIR / "route_dessin.jpg"
        }

        self.image = pygame.image.load(str(images[self.terrain]))

        self.image = pygame.transform.scale(self.image, (self.taille, self.taille))



    def draw(self,screen):

        x=self.colonne * self.taille
        y=self.ligne * self.taille
        screen.blit(self.image,(x,y))