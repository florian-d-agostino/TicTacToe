import pygame
import random

pygame.init()

#Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BACKGROUND_C = (7, 29, 66)

#Variables
line_w = 10
player = "X"
game_over = False

#Plateau
board = [["", "", ""],
         ["", "", ""],
         ["", "", ""]
]

# --- Style --- #

#Fenêtre
def center(widht):
    return screen_w //2 - widht // 2

screen_w = 600
screen_h = 600
screen = pygame.display.set_mode((screen_w, screen_h))

#Font
font = pygame.font.SysFont(None, 120)
font_menu = pygame.font.SysFont(None, 36)

#Menu
menu_w = 600
menu_h = 600

size_menu = pygame.Surface((menu_w, menu_h))
center_menu = size_menu.get_rect(center=(screen_w//2, screen_h//2))

#Bouton
button_w = 300
button_h = 50

button_pvp = pygame.Rect(center(button_w), 100, button_w, button_h)
button_pvai = pygame.Rect(center(button_w), 180, button_w, button_h)
button_ia = pygame.Rect(center(button_w), 260, button_w, button_h)
button_quit = pygame.Rect(center(button_w), 400, button_w, button_h)

buttons = [
    (button_pvp, "Joueur Vs Joueur"),
    (button_pvai, "Joueur vs IA"),
    (button_ia, f"Niveau de difficulté : "),
    (button_quit, "Quitter")
]

#________________________________________________________#
#                       FONCTIONS                        #
#‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾#

# --- AFFICHAGE --- #

#Affichage
def draw_button(rect, text):
    pygame.draw.rect(screen, (180, 180, 180), rect, border_radius=10)
    txt = font_menu.render(text, True,(0,0,0))
    screen.blit(txt, (rect.x + rect.width // 2 - txt.get_width()//2,
                      rect.y + rect.height//2 - txt.get_height()//2))
    
def draw_buttons():
    for rect, text in buttons:
        draw_button(rect, text)   

def draw_grid():
    screen.fill(BACKGROUND_C)
    for x in range(1, 3):
        pygame.draw.line(screen, WHITE, (0, x * 200), (screen_w, x*200), line_w)
        pygame.draw.line(screen, WHITE, (x * 200, 0), (x * 200, screen_h), line_w)     

def draw_symbols():
    for i in range(3):
        for j in range(3):
            if board[i][j] != "":
                symbol = font.render(board[i][j], True, WHITE)
                x = j * 200 + 70
                y = i * 200 + 50
                screen.blit(symbol, (x, y))

def draw_all():
    draw_grid()
    draw_symbols()

#Ia
def ia_easy(board, signe):     
        ia_easy = []
        for i in range(3):
            for n in range(3):
                if board[i][n] == "":
                    case = i * 3 + n
                    ia_easy.append(case)
        return random.choice(ia_easy)

def ia_medium(board, signe):     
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

        #Fourchette blocante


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

#dico_ia
ia_lvls = {
    1: ia_easy,
    2: ia_medium,
    3: ia_hard
}

def ordinateur(board, signe, level):
        return ia_lvls[level](board,signe)

#Mecanique  
def game():
        global player
        global game_over

        x, y = mouse
        i = y // 200
        j = x // 200
        
        if board[i][j] == "":
            board[i][j] = player
        print(f"Clic : {i}, {j}")

        end_game()

        player = "X" if player == "O" else "O"
           
def win_tie(signe):
    # win
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and (board[i][2] == player or board[i][2] == signe):
            return 1
    for i in range(3):
        if board[0][i] == board[1][i] == board[2][i] and (board[2][i] == player or board[2][i] == signe):
            return 1
    if board[0][0] == board[1][1] == board[2][2] and (board[2][2] == player or board[2][2] == signe):
        return 1
    if board[0][2] == board[1][1] == board[2][0] and (board[2][0] == player or board[2][0] == signe):
        return 1
    # tie
    for r in board:
        if "" in r:
            return "continue"
    return 0

def end_game():
    global game_over
    state = win_tie(player)
    if state == 1:
        print(f"Le joueur {player} à gagné")
        game_over = True
    if state == 0:
        print("Match nul ! Ex æquo !")
        game_over = True
       
def reset_board():
    global board, player
    board = [
    ["", "", ""],
    ["", "", ""],
    ["", "", ""]]
    player = "X"

def click_reset():
    global game_over
    if game_over:
        reset_board()
        game_over = False
        return True
    return False

def total_game():
    if game() == True:
        reset_board()


# --- Boucle --- #
run = True
while run:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.MOUSEBUTTONUP:
            mouse= pygame.mouse.get_pos()
            if click_reset():
                continue
            total_game()


    draw_all()
    pygame.display.update()

pygame.quit()

