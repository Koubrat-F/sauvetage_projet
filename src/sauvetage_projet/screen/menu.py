import  pygame 
import screen_manager

font = pygame.font.SysFont(None,30)
BUTTON_SIMULATION = pygame.Rect(300,250,400,70)
BUTTON_PLACEMENT = pygame.Rect(300,360,400,70)

def handle_event(event):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if BUTTON_SIMULATION.collidepoint(event.pos):
                screen_manager.switch_to("simulation")
            elif BUTTON_PLACEMENT.collidepoint(event.pos):
                screen_manager.switch_to("placement")

def draw(screen):
    title= font.render("systeme multia agent",True,(255,255,255))
    screen.blit(title,(280,150))
    buttons = [(BUTTON_PLACEMENT,"placement"),
                (BUTTON_SIMULATION,"simulation")]
    for bouton, text in buttons:
        color = (100,160,220) if bouton.collidepoint(pygame.mouse.get_pos()) else (70,120,180)

        pygame.draw.rect(screen,color,bouton,border_radius=10)
        label = font.render(text,True,(255,255,255))#ici le texte du boutons
        screen.blit(label,label.get_rect(center=bouton.center))