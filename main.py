import pygame
import sys
from minimax import best_move, minimax

BOARD_WIDTH = 600
PANEL_WIDTH = 200
WIDTH, HEIGHT = BOARD_WIDTH + PANEL_WIDTH, 600
LINE_WIDTH = 15
BOARD_ROWS, BOARD_COLS = 3, 3
SQUARE_SIZE = BOARD_WIDTH // BOARD_COLS
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25
SPACE = SQUARE_SIZE // 4

BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
CIRCLE_COLOR = (239, 231, 200)
CROSS_COLOR = (66, 66, 66)
BUTTON_COLOR = (50, 50, 50)
BUTTON_TEXT_COLOR = (255, 255, 255)
MESSAGE_TEXT_COLOR = (255, 255, 255)

BUTTON_WIDTH = 150
BUTTON_HEIGHT = 40
BUTTON_Y = HEIGHT - 70
BUTTON_X = BOARD_WIDTH + (PANEL_WIDTH - BUTTON_WIDTH) // 2

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Tic-Tac-Toe')
screen.fill(BG_COLOR)

FONT = pygame.font.SysFont('dejavuserif', 30)
MESSAGE_FONT = pygame.font.SysFont('dejavuserif', 20)

board = [[None for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]
game_message = ""

def draw_lines():
    """Draws the grid lines on the board."""
    pygame.draw.line(screen, LINE_COLOR, (0, SQUARE_SIZE), (BOARD_WIDTH, SQUARE_SIZE), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * SQUARE_SIZE), (BOARD_WIDTH, 2 * SQUARE_SIZE), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (SQUARE_SIZE, 0), (SQUARE_SIZE, BOARD_WIDTH), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2 * SQUARE_SIZE, 0), (2 * SQUARE_SIZE, BOARD_WIDTH), LINE_WIDTH)

def draw_figures():
    """Draws the 'X' and 'O' figures on the board."""
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 'O':
                pygame.draw.circle(screen, CIRCLE_COLOR, (int(col * SQUARE_SIZE + SQUARE_SIZE // 2), int(row * SQUARE_SIZE + SQUARE_SIZE // 2)), CIRCLE_RADIUS, CIRCLE_WIDTH)
            elif board[row][col] == 'X':
                pygame.draw.line(screen, CROSS_COLOR, (col * SQUARE_SIZE + SPACE, row * SQUARE_SIZE + SQUARE_SIZE - SPACE), (col * SQUARE_SIZE + SQUARE_SIZE - SPACE, row * SQUARE_SIZE + SPACE), CROSS_WIDTH)
                pygame.draw.line(screen, CROSS_COLOR, (col * SQUARE_SIZE + SPACE, row * SQUARE_SIZE + SPACE), (col * SQUARE_SIZE + SQUARE_SIZE - SPACE, row * SQUARE_SIZE + SQUARE_SIZE - SPACE), CROSS_WIDTH)

def draw_panel():
    """Draws the side panel with the restart button."""
    pygame.draw.rect(screen, BG_COLOR, (BOARD_WIDTH, 0, PANEL_WIDTH, HEIGHT))
    button_rect = pygame.Rect(BUTTON_X, BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT)
    pygame.draw.rect(screen, BUTTON_COLOR, button_rect)
    
    text_surf = FONT.render("Restart", True, BUTTON_TEXT_COLOR)
    text_rect = text_surf.get_rect(center=button_rect.center)
    screen.blit(text_surf, text_rect)
    
    if game_message:
        msg_surf = MESSAGE_FONT.render(game_message, True, MESSAGE_TEXT_COLOR)
        msg_rect = msg_surf.get_rect(center=(BOARD_WIDTH + PANEL_WIDTH // 2, HEIGHT // 2))
        screen.blit(msg_surf, msg_rect)
    
    return button_rect

def mark_square(row, col, player):
    """Marks a square with the current player's symbol."""
    board[row][col] = player

def available_square(row, col):
    """Checks if a square is available for a move."""
    return board[row][col] is None

def is_board_full():
    """Checks if the board is full."""
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] is None:
                return False
    return True

def check_win(player):
    """Checks if a player has won the game."""
    for col in range(BOARD_COLS):
        if board[0][col] == player and board[1][col] == player and board[2][col] == player:
            return True
    for row in range(BOARD_ROWS):
        if board[row][0] == player and board[row][1] == player and board[row][2] == player:
            return True
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True
    if board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True
    return False

def restart():
    """Resets the game state and redraws the board."""
    global game_message
    screen.fill(BG_COLOR)
    draw_lines()
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            board[row][col] = None
    game_message = ""
    return 'X', False

draw_lines()
player = 'X'
game_over = False

while True:
    restart_button_rect = draw_panel()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN and not game_over and player == 'X':
            mouseX = event.pos[0]
            mouseY = event.pos[1]
            if mouseX < BOARD_WIDTH:
                clicked_row = int(mouseY // SQUARE_SIZE)
                clicked_col = int(mouseX // SQUARE_SIZE)
                
                if available_square(clicked_row, clicked_col):
                    mark_square(clicked_row, clicked_col, player)
                    if check_win(player):
                        game_over = True
                        game_message = "You Won!" #WELL THIS IS NEVER POSSIBLE BUT MAYBE YOU TWEAKED THE FILES TO WIN?
                    draw_figures()
                    player = 'O'
        

        if event.type == pygame.MOUSEBUTTONDOWN and restart_button_rect.collidepoint(event.pos):
            player, game_over = restart()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                player, game_over = restart()

    if not game_over and player == 'O':
        row, col = best_move(board, check_win, is_board_full, mark_square, available_square, BOARD_ROWS, BOARD_COLS)
        if row != -1 and col != -1:
            mark_square(row, col, 'O')
            if check_win('O'):
                game_over = True
                game_message = "Computer Won!"
            draw_figures()
            player = 'X'
    
    if not game_over and is_board_full():
        game_over = True
        game_message = "Draw!"

    pygame.display.update()

