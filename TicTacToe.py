import pygame
import random

pygame.init()
pygame.mixer.init()

#________________________________________________________#
#                   PARAMETRES & COULEUR                 #
#‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾#
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BACKGROUND_C = pygame.image.load("assets/background.png")
BACKGROUND_C = pygame.transform.scale(BACKGROUND_C,(600, 600))

screen_w = 600
screen_h = 600
screen = pygame.display.set_mode((screen_w, screen_h))
line_w = 10



#Fonts
font = pygame.font.SysFont(None, 120)
font_menu = pygame.font.SysFont(None, 36)


background = pygame.image.load("assets/background2.png")
background = pygame.transform.scale(background,(600, 600))

#Fonction centrer boutons
def center(width):
    return screen_w // 2 - width // 2


#________________________________________________________#
#                       VARIABLES                        #
#‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾#

board = [["", "", ""],
         ["", "", ""],
         ["", "", ""]]

player = "X"
game_over = False
play_mode = None   
end_message = ""

# Niveaux de l'IA
ia_level = 1   



#________________________________________________________#
#                       IA                               #
#‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾#
def ia_easy(board, signe):    
        """IA Facile - Random """ 
        ia_easy = []
        for i in range(3):
            for n in range(3):
                if board[i][n] == "":
                    case = i * 3 + n
                    ia_easy.append(case)
        return random.choice(ia_easy)

def ia_medium(board, signe):   
        """IA Moyenne - Tente coup gagnant ou bloque coup adv et random"""  
        #Si coup gagnant
        for i in range(3):
            for n in range(3):
                if board[i][n] == "":
                    board[i][n] = signe
                    if win_tie(signe) == 1:
                        board[i][n] = ""
                        return i*3 + n
                    board[i][n] = ""

        #Si adversaire gagnant
        signe_adv = "O" if signe == "X" else "X"
        for i in range(3):
            for n in range(3):
                if board[i][n] == "":
                    board[i][n] = signe_adv
                    if win_tie(signe_adv) == 1:
                        board[i][n] = ""
                        return i*3 + n
                    board[i][n] = ""

        #Sinon aléatoire
        ia_random = []
        for i in range(3):
            for n in range(3):
                if board[i][n] == "":
                    ia_random.append(i*3 + n)

        return random.choice(ia_random)

def ia_hard(board, signe):
        """IA Difficile - Tente coup, bloque, Fourchette, joue angle, joue coté, random"""
        #Coup gagnant
        for i in range(3):
            for n in range(3):
                if board[i][n] == "":
                    board[i][n] = signe
                    if win_tie(signe) == 1:
                        board[i][n] = ""
                        return i*3 + n
                    board[i][n] = ""

        #Coup bloque
        signe_adv = "O" if signe == "X" else "X"
        for i in range(3):
            for n in range(3):
                if board[i][n] == "":
                    board[i][n] = signe_adv
                    if win_tie(signe_adv) == 1:
                        board[i][n] = ""
                        return i*3 + n
                    board[i][n] = ""

        #Fourchette gagnante
        signe_adv = "O" if signe == "X" else "X"
        for i in range(3):
            for n in range(3):
                if board[i][n] == "":
                    board[i][n] = signe
                    win_gain = 0
                    for j in range(3):
                        for k in range(3):
                            if board[j][k] == "":
                                board[j][k] = signe
                                if win_tie(signe) == 1:
                                    win_gain += 1
                                board[j][k] = ""
                    board[i][n] = ""

                    if win_gain >=2:
                        return(i, n)

        #Prendre centre
        if board[1][1] == "":
            return 4

        #Joue coin
        if board[0][0] == "":
            return 0
        if board[0][2] == "":
            return 2
        if board[2][0] == "":
            return 6
        if board[2][2] ==  "":
            return 8

        #Joue coté 
        if board[0][1] ==  "":
            return 1
        if board[1][0] ==  "":
            return 3
        if board[1][2] ==  "":
            return 5
        if board[2][1] ==  "":
            return 7

ia_lvls = {
    #Selection niveau d'IA Menu
    1: ia_easy,
    2: ia_medium,
    3: ia_hard
}

def ordinateur(board, signe, level):
    """Index IA pr retourner 0 ou 8 a la palce de l'index"""
    return ia_lvls[level](board, signe)

def cycle_ia_level():
    """Cycle bouton IA"""
    global ia_level
    ia_level += 1
    if ia_level > 3:
        ia_level = 1


#________________________________________________________#
#                    LOGIQUE DE JEU                      #
#‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾#
def reset_board():
    global board, player, game_over
    board = [["", "", ""], ["", "", ""], ["", "", ""]]
    player = "X"
    game_over = False

def win_tie(signe):
    #Gagne
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == signe:
            return 1
    for i in range(3):
        if board[0][i] == board[1][i] == board[2][i] == signe:
            return 1
    if board[0][0] == board[1][1] == board[2][2] == signe:
        return 1
    if board[0][2] == board[1][1] == board[2][0] == signe:
        return 1

    #Nul
    for r in board:
        if "" in r:
            return "continue"
    return 0

def end_game():
    global game_over, end_message
    state = win_tie(player)

    if state == 1:
        end_message = f"Le joueur {player} a gagné"
        print(end_message)
        game_over = True
        

    elif state == 0:
        end_message = "Match nul ! "
        print(end_message)
        game_over = True
        
def play_move_human(mouse):
    """Dessin symbole Joueur"""
    global player

    x, y = mouse
    i = y // 200
    j = x // 200

    if board[i][j] == "":
        board[i][j] = player
        print(f"Clic : {i}, {j}")
        end_game()
        if not game_over:
            player = "X" if player == "O" else "O"

def play_move_ia():
    """Dessin symbole IA"""
    global player

    pos = ordinateur(board, player, ia_level)
    if pos is None:
        return

    i = pos // 3
    j = pos % 3

    if board[i][j] == "":
        board[i][j] = player
        end_game()
        if not game_over:
            player = "X" if player == "O" else "O"


#________________________________________________________#
#                       AFFICHAGE                        #
#‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾#
def draw_grid():
    """Dessin de la grille"""
    screen.blit(background, (0, 0))
    for x in range(1, 3):
        pygame.draw.line(screen, WHITE, (0, x * 200), (screen_w, x * 200), line_w)
        pygame.draw.line(screen, WHITE, (x * 200, 0), (x * 200, screen_h), line_w)

def draw_symbols():
    """Symbole X ou O"""
    for i in range(3):
        for j in range(3):
            if board[i][j] != "":
                symbol = font.render(board[i][j], True, WHITE)
                screen.blit(symbol, (j * 200 + 70, i * 200 + 50))

def draw_all():
    """Regroupe tout les affichages"""
    draw_grid()
    draw_symbols()
    draw_reset_button()


#________________________________________________________#
#                    MENU & BOUTONS                      #
#‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾#

#Dimension Bouton
button_w = 300
button_h = 50
#Emplacements Boutons
button_pvp = pygame.Rect(center(button_w), 100, button_w, button_h)
button_pvai = pygame.Rect(center(button_w), 180, button_w, button_h)
button_ia = pygame.Rect(center(button_w), 260, button_w, button_h)
button_quit = pygame.Rect(center(button_w), 400, button_w, button_h)
button_reset = pygame.Rect(screen_w - 90, 10, 80, 40)

def draw_button(rect, text):
    pygame.draw.rect(screen, (180, 180, 180), rect, border_radius=10)
    txt = font_menu.render(text, True, BLACK)
    screen.blit(txt, (rect.centerx - txt.get_width() // 2,
                      rect.centery - txt.get_height() // 2))

def draw_menu():
    screen.blit(background, (0, 0))

    if end_message != "":
        txt = font_menu.render(end_message, True, WHITE)
        screen.blit(txt, (center(txt.get_width()),40))

    draw_button(button_pvp, "Joueur Vs Joueur")
    draw_button(button_pvai, "Joueur vs IA")
    draw_button(button_ia, f"Difficulté : {ia_level}")
    draw_button(button_quit, "Quitter")

def handle_menu_click(mouse):
    global play_mode

    if button_pvp.collidepoint(mouse):
        play_mode = "PVP"
        reset_board()

    elif button_pvai.collidepoint(mouse):
        play_mode = "IA"
        reset_board()

    elif button_ia.collidepoint(mouse):
        cycle_ia_level()

    elif button_quit.collidepoint(mouse):
        pygame.quit()
        exit()

def draw_reset_button():
    """Bouton reset"""
    pygame.draw.rect(screen, (200, 50, 50), button_reset, border_radius=8)
    txt = font_menu.render("Reset", True, WHITE)
    screen.blit(txt, (button_reset.centerx - txt.get_width()//2,
                      button_reset.centery - txt.get_height()//2))

#________________________________________________________#
#                       MUSIQUE                          #
#‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾#
pygame.mixer.music.load("assets/song/Pixelated_Wings.mp3")
pygame.mixer.music.set_volume(0.2)
pygame.mixer.music.play(-1)

#________________________________________________________#
#                       BOUCLE PRINCIPALE                #
#‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾#
run = True
while run:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.MOUSEBUTTONUP:
            mouse = pygame.mouse.get_pos()

            # ----- MENU -----
            if play_mode is None: 
                handle_menu_click(mouse)

            # ----- PARTIE -----
            else:                

                if button_reset.collidepoint(mouse):
                    reset_board()
                    continue
                if game_over:
                    play_mode = None
                    game_over = False
                    reset_board()
                else:
                    if play_mode == "PVP":
                        play_move_human(mouse)

                    elif play_mode == "IA":
                        play_move_human(mouse)
                        if not game_over:
                            play_move_ia()

    # ----- DESSIN -----
    if play_mode is None:
        draw_menu()
    else:
        draw_all()

    pygame.display.update()

pygame.quit()
