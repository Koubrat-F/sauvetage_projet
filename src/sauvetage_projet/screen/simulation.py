import  pygame 

import screen_manager
from carte.Map import Map 
font = pygame.font.SysFont(None,30)
carte = Map()
BUTTON_ARRET = pygame.Rect(carte.largeur + 30, 50, 140, 40)
BUTTON_START = pygame.Rect(carte.largeur +30,100,140,40)
BUTTON_MENU = pygame.Rect(carte.largeur +30,100,140,40)


def handle_event(event):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if BUTTON_ARRET.collidepoint(event.pos):
            return (["running",False]) 
        if BUTTON_MENU.collidepoint(event.pos):
            screen_manager.switch_to("menu")

    
def draw(screen):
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
    """
    pygame.draw.rect(screen,(200,50,50),BUTTON_ARRET)
    text = font.render("arret",True,(255,255,255))
    screen.blit(text,text.get_rect(center=BUTTON_ARRET.center))

    pygame.draw.rect(screen,(200,50,50),BUTTON_START)
    text = font.render("Start",True,(255,255,255))
    screen.blit(text,text.get_rect(center=BUTTON_START.center))"""
    