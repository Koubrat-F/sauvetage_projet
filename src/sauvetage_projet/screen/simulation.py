import  pygame 
from victime.Victime import Victime
import screen_manager
import time
from carte.Map import Map 
font = pygame.font.SysFont(None,30)
carte = Map()
victime1 = Victime(1,12,12)
carte.grille_case[0][0].ajout_victime(victime1)
BUTTON_ARRET = pygame.Rect(carte.largeur + 30, 50, 140, 40)
BUTTON_START = pygame.Rect(carte.largeur +30,100,140,40)
BUTTON_MENU = pygame.Rect(carte.largeur +30,150,140,40)

temps_depart = None
deplacement_effectue = False




def handle_event(event):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if BUTTON_ARRET.collidepoint(event.pos):
            return (["running",False]) 
        if BUTTON_MENU.collidepoint(event.pos):
            screen_manager.switch_to("menu")

    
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
    if temps_depart is None:
        temps_depart = pygame.time.get_ticks()

    # Attendre 5 secondes sans bloquer Pygame
    if not deplacement_effectue:
        if pygame.time.get_ticks() - temps_depart >= 5000:
            carte.grille_case[0][0].remove_victime(victime1)
            carte.grille_case[0][3].ajout_victime(victime1)
            deplacement_effectue = True
    
