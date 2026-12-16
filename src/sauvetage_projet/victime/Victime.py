import pygame
from pathlib import Path 

PROJECT_DIR= Path(__file__).resolve().parent.parent
ASSET_DIR= PROJECT_DIR / "assets"
class Victime :
    def __init__ (self, niveau, pv_max, pv):
        self.niveau=niveau
        self.pv_max=pv_max
        self.pv =pv

        images = {
            1: ASSET_DIR / "victime_nv_1.jpg",
            2 :ASSET_DIR / "victime_nv_2.jpg",
            3 : ASSET_DIR / "victime_nv_3.jpg",
            0: ASSET_DIR/ "victime_morte.jpg"
        }

        self.image = pygame.image.load(str(images[niveau]))

    def draw (self,screen, taille,colonne,ligne):

        self.image = pygame.transform.scale(self.image, (taille/2, taille/2))
        x=colonne * taille
        y=ligne * taille
        screen.blit(self.image,(x,y))
    
