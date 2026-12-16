import pygame
from pathlib import Path 
from .Terrain import Terrain
PROJECT_DIR= Path(__file__).resolve().parent.parent
ASSET_DIR= PROJECT_DIR / "assets"
class Case :
    
    def  __init__ (self,ligne,colonne,terrain,taille ):
        self.ligne=ligne
        self.colonne=colonne
        self.terrain=terrain
        self.taille=taille
        self.victime = None
        self.agent =None
        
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
        if self.victime != None:
            self.victime.draw(screen,self.taille,self.colonne,self.ligne)
    
    def ajout_victime(self,new_victime):
        if self.victime== None :
            self.victime = new_victime
        
    
    def ajout_agent(self, new_agent):
        self.agent = self.agent + new_agent
    
    def remove_victime(self, old_victime):
        self.victime= None
    def remove_agent(self, old_agent):
        self.agent.remove(old_agent)

        