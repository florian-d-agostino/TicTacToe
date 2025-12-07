import pygame
pygame.init()

# ----- Fenêtre -----
def center(width):
    return screen_w // 2 - width // 2

screen_w = 600
screen_h = 600
screen = pygame.display.set_mode((screen_w, screen_h))
pygame.display.set_caption("Test Boutons")

# ----- Polices -----
font_menu = pygame.font.SysFont(None, 36)

# ----- Boutons -----
button_w = 300
button_h = 50

button_pvp  = pygame.Rect(center(button_w), 100, button_w, button_h)
button_pvai = pygame.Rect(center(button_w), 180, button_w, button_h)
button_ia   = pygame.Rect(center(button_w), 260, button_w, button_h)
button_quit = pygame.Rect(center(button_w), 400, button_w, button_h)

# Liste des boutons
buttons = [
    (button_pvp,  "Joueur vs Joueur"),
    (button_pvai, "Joueur vs IA"),
    (button_ia,   "IA"),
    (button_quit, "Quitter")
]

# ----- Fonctions -----
def draw_button(rect, text):
    pygame.draw.rect(screen, (180, 180, 180), rect, border_radius=10)

    txt = font_menu.render(text, True, (0, 0, 0))
    screen.blit(
        txt,
        (
            rect.x + rect.width // 2 - txt.get_width() // 2,
            rect.y + rect.height // 2 - txt.get_height() // 2
        )
    )

def draw_buttons():
    for rect, txt in buttons:
        draw_button(rect, txt)

# ----- Boucle de jeu -----
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((230, 230, 230))      # fond gris clair
    draw_buttons()                    # affichage des boutons

    pygame.display.update()

pygame.quit()
