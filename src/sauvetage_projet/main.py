import pygame
pygame.init()
from screen import menu, simulation ,placement
import screen_manager
from pathlib import Path 
import json

PROJECT_DIR= Path(__file__).resolve().parent
MAP_FILE= PROJECT_DIR / "config"/"map.json"
with open(MAP_FILE , "r", encoding="utf-8")as fichier:
            donnees = json.load(fichier)



screen= pygame.display.set_mode((1000, 700),pygame.RESIZABLE)


clock = pygame.time.Clock()

screens ={ "menu":menu , "simulation":simulation, "placement":placement}

screen_manager.switch_to("menu")

ancien_ecran = None

simulation.initialisation(donnees)
screen = pygame.display.get_surface()
running= True
"""
ici la fonction sers pour la redimention de la fenetre en fonction de la map
"""
def redimensionner_fenetre():
    global screen

    largeur = simulation.carte.largeur + 200
    hauteur = simulation.carte.hauteur

    screen = pygame.display.set_mode((largeur, hauteur),pygame.RESIZABLE)

    print("Fenêtre redimensionnée :", screen.get_size())

while running:
    result = None

    
    if screen_manager.current_screen != ancien_ecran:

        ancien_ecran = screen_manager.current_screen

        if ancien_ecran == "simulation":
            simulation.initialisation(donnees)
            redimensionner_fenetre()
            

    for event in pygame.event.get():

        if event.type == pygame.MOUSEBUTTONDOWN:
            print("MAIN : clic détecté", event.pos)
        if event.type == pygame.QUIT:
            running = False

        elif screen_manager.current_screen == "menu":
            result = menu.handle_event(event)

        elif screen_manager.current_screen == "simulation":
            result = simulation.handle_event(event)

        elif screen_manager.current_screen == "placement":
            result = placement.handle_event(event)

        if result == ["running", False]:
            running = False
    screen.fill((255,255,255))
    screens[screen_manager.current_screen].draw(screen)

    pygame.display.flip()
    clock.tick(60)
pygame.quit()
