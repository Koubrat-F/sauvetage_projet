import pygame
pygame.init()
from screen import menu, simulation ,placement
import screen_manager




screen= pygame.display.set_mode((1000, 700))


clock = pygame.time.Clock()

screens ={ "menu":menu , "simulation":simulation, "placement":placement}

screen_manager.switch_to("menu")




running= True
 
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        else :
            result = screens[screen_manager.current_screen].handle_event(event)

            if result == ["running",False] :
                running = False

    screen.fill((255,255,255))
    screens[screen_manager.current_screen].draw(screen)

    pygame.display.flip()
    clock.tick(60)
pygame.quit()
