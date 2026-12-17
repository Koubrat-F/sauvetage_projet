import  pygame 
from victime.Victime import Victime
import screen_manager
import time
import json

from carte.Map import Map 
from pathlib import Path 
"""
ici on ouvre les differents json pour le bouton deroulant afin de choisir la map 
"""
PROJECT_DIR= Path(__file__).resolve().parent.parent
MAP_FILE= PROJECT_DIR / "config"/"map.json"
with open(MAP_FILE , "r", encoding="utf-8")as fichier:
            map1 = json.load(fichier)
MAP_FILE= PROJECT_DIR / "config"/"map2.json"
with open(MAP_FILE , "r", encoding="utf-8")as fichier:
            map2 = json.load(fichier)

"""
ici on met nos variables à None ou etat de base pour les avoir quand on va appelre initialiser
"""
font = pygame.font.SysFont(None,30)
victimes =[]
moteur =None
carte = None
victime1 = None

temps_depart = None
deplacement_effectue = False


"""
ici création des boutons et du bouton slide (possible d'en ajouter)
"""
BUTTON_ARRET = None
BUTTON_START = None
BUTTON_MENU = None
MENU_MAP = None #ici le bouton deroulant pour faire le choix des maps 
OPTIONS = ["Map 1", "Map 2", "Map 3"]
menu_ouvert = False
choix = "Map 1"


"""
ici la fonction pour initialiser la simulation et toute nos classes 
elle est appele au debut du main, puis à chaque fois qu'on reviens sur l'ecran simulation, de plus elle se reutilise quand on change la map
elle prend en paramettre le json. SI PAS ENCORE FAIRE LES TESTS DANS LES CLASSE AVEC LES THROWS POUR VERIFIER LA BONNE TENEUR DU JSON
"""

def initialisation(donnees):
    global carte, victime1
    global temps_depart, deplacement_effectue
    global BUTTON_ARRET, BUTTON_START, BUTTON_MENU, MENU_MAP
    print (" INIT APPELE ICI")
    carte = Map()
    
   
    print ("carte bien print /n /n")
    victime1 = Victime(1,12,12)
    carte.grille_case[0][0].ajout_victime(victime1)

    temps_depart = None
    deplacement_effectue = False
    BUTTON_ARRET = pygame.Rect(carte.largeur + 30, 50, 140, 40)
    BUTTON_START = pygame.Rect(carte.largeur +30,100,140,40)
    BUTTON_MENU = pygame.Rect(carte.largeur +30,150,140,40)
    MENU_MAP = pygame.Rect(carte.largeur +30,200,140,40)


"""
ici notre fonction qui gere les event de la souris, appele par le main en boucle (main delegue l draw et event à l'ecran en cours grace au gestionnaire)
"""

def handle_event(event):
    global menu_ouvert, choix
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        print("Clic reçu :", event.pos)
        print("Bouton MENU :", BUTTON_MENU,
            BUTTON_MENU.collidepoint(event.pos))
        print("Bouton ARRÊT :", BUTTON_ARRET,
            BUTTON_ARRET.collidepoint(event.pos))
        if BUTTON_ARRET.collidepoint(event.pos):
            return (["running",False]) 
        if BUTTON_MENU.collidepoint(event.pos):
            print("menu change good")
            screen_manager.switch_to("menu")
            return
   
   
        if MENU_MAP.collidepoint(event.pos):
            menu_ouvert = not menu_ouvert
            return

        # Choisir une carte
        elif menu_ouvert:
            for i, option in enumerate(OPTIONS):
                rect = pygame.Rect(
                    MENU_MAP.x,
                    MENU_MAP.bottom + i * 40,
                    MENU_MAP.width,
                    40
                )

                if rect.collidepoint(event.pos):
                    choix = option
                    menu_ouvert = False
            return
    
"""
ici pour draw c'est comme event, on se fait appeler par le main, il draw la map et les boutons et s'adpate à chaque changement
ATTENTION BOUTTON COORDONNE PAS TOTALEMENT ADAPTE À LA MAP!! QUE POUR LE X PAS LE Y ETC 
DONC PENSER PLUS TARD À BIEN VERIFIER
leur couleur et le forme sont celle de base quand j'ai demandé un exemple de boutton à chat gpt pour aprendre
si vous voulez changez c'est possible !

si y'a encore la partie deplacement c'est voué à disparaitre. elle va partir dans la fonction tour avec le moteur. en attendant elle est ici pour tester les deplacement et les tick de temps
"""
    
def draw(screen):
    global temps_depart, deplacement_effectue
    title= font.render("systeme multia agent",True,(255,255,255))
    screen.blit(title,(280,150))
    
    carte.draw(screen)
    buttons = [(BUTTON_ARRET,"Arret"),
                (BUTTON_START,"Start"),
                (BUTTON_MENU,"Menu")]
    for bouton , text in buttons:
        color = (100,160,220) if bouton.collidepoint(pygame.mouse.get_pos()) else (70,120,180)

        pygame.draw.rect(screen,color,bouton,border_radius=10)
        label = font.render(text,True,(255,255,255))#ici le texte du boutons
        screen.blit(label,label.get_rect(center=bouton.center))
    
    #ici bouton glissant
    pygame.draw.rect(screen, (70, 120, 180), MENU_MAP)
    texte = font.render(choix, True, (255, 255, 255))
    screen.blit(texte, (MENU_MAP.x + 10, MENU_MAP.y + 8))

    # Afficher les choix si le menu est ouvert
    if menu_ouvert:
        for i, option in enumerate(OPTIONS):
            rect = pygame.Rect(
                MENU_MAP.x,
                MENU_MAP.bottom + i * 40,
                MENU_MAP.width,
                40
            )

            pygame.draw.rect(screen, (150, 150, 150), rect)

            texte = font.render(option, True, (255, 255, 255))
            screen.blit(texte, (rect.x + 10, rect.y + 8))
    if temps_depart is None:
        temps_depart = pygame.time.get_ticks()
    

    # Attendre 5 secondes sans bloquer Pygame
    if not deplacement_effectue:
        if pygame.time.get_ticks() - temps_depart >= 5000:
            carte.grille_case[0][0].remove_victime(victime1)
            carte.grille_case[0][3].ajout_victime(victime1)
            deplacement_effectue = True
    
