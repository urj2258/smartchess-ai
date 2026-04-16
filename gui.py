import pygame
import sys
from chessBoard import ChessBoard
from ai import minimax
import copy
import os

# Constants & Dimensions
HEADER_HEIGHT = 65
BOARD_WIDTH = 640
PANEL_WIDTH = 260
WIDTH = BOARD_WIDTH + PANEL_WIDTH
HEIGHT = BOARD_WIDTH + HEADER_HEIGHT

ROWS, COLS = 8, 8
SQUARE_SIZE = BOARD_WIDTH // COLS

# Classic modern theme (beige and brown)
WHITE = (240, 217, 181)  # Soft Beige
BLACK = (181, 136, 99)   # Soft Brown

# UI Colors (Warm Wood + Dark UI)
HEADER_BG = (30, 30, 35)               # Soft dark background
PANEL_BG = (42, 43, 44)                # Soft dark gray for right panel
DIVIDER_COLOR = (70, 75, 80)           # Subtle divider lines
TEXT_COLOR = (240, 240, 240)
BUTTON_COLOR = (60, 100, 140)          # Soft blue/gray
BUTTON_HOVER = (80, 120, 160)

# Highlights
HIGHLIGHT = (255, 255, 51, 120)        # Selected Square Glow (alpha)
MOVE_HIGHLIGHT = (0, 0, 0, 40)         # Transparent circles for valid moves
LAST_MOVE_COLOR = (205, 210, 106, 120) # Distinct color for last move

# Piece Images
piece_images = {}

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def load_images():
    pieces = ['wp', 'bp', 'wr', 'br', 'wn', 'bn', 'wb', 'bb', 'wq', 'bq', 'wk', 'bk']
    for piece in pieces:
        path = resource_path(f"assets/{piece}.png")
        image = pygame.image.load(path).convert_alpha()
        image = pygame.transform.smoothscale(image, (SQUARE_SIZE, SQUARE_SIZE))
        piece_images[piece] = image

def draw_board(screen):
    colors = [WHITE, BLACK]
    for row in range(ROWS):
        for col in range(COLS):
            color = colors[(row + col) % 2]
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE + HEADER_HEIGHT, SQUARE_SIZE, SQUARE_SIZE))

def draw_pieces(screen, board):
    for y in range(8):
        for x in range(8):
            piece = board.grid[y][x]
            if piece:
                symbol = board.get_piece_symbol(piece)
                prefix = 'w' if piece.color == 'white' else 'b'
                name = prefix + symbol.lower()
                image = piece_images.get(name)
                if image:
                    screen.blit(image, (x * SQUARE_SIZE, y * SQUARE_SIZE + HEADER_HEIGHT))

def highlight_square(screen, col, row, color=HIGHLIGHT):
    s = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
    if len(color) == 4:
        s.fill(color)
        screen.blit(s, (col * SQUARE_SIZE, row * SQUARE_SIZE + HEADER_HEIGHT))
    else:
        pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE + HEADER_HEIGHT, SQUARE_SIZE, SQUARE_SIZE), 4)

def draw_move_circles(screen, moves):
    radius = SQUARE_SIZE // 6
    s = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
    pygame.draw.circle(s, MOVE_HIGHLIGHT, (SQUARE_SIZE // 2, SQUARE_SIZE // 2), radius)
    for col, row in moves:
        screen.blit(s, (col * SQUARE_SIZE, row * SQUARE_SIZE + HEADER_HEIGHT))

def square_to_coords(square):
    col = ord(square[0]) - ord('a')
    row = 8 - int(square[1])
    return col, row

def draw_message(screen, message):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((20, 20, 25, 180)) # Dark transparent overlay across full screen
    screen.blit(overlay, (0, 0))
    
    msg_font = pygame.font.SysFont("Segoe UI", 56, bold=True)
    text = msg_font.render(message, True, (255, 255, 255))
    shadow = msg_font.render(message, True, (0, 0, 0))
    rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(shadow, (rect.x + 4, rect.y + 4))
    screen.blit(text, rect)

def draw_button(screen, text, x, y, w, h, font, mouse_pos):
    color = BUTTON_HOVER if pygame.Rect(x, y, w, h).collidepoint(mouse_pos) else BUTTON_COLOR
    pygame.draw.rect(screen, (20, 20, 25), (x + 2, y + 2, w, h), border_radius=8) # Shadow
    pygame.draw.rect(screen, color, (x, y, w, h), border_radius=8)
    label = font.render(text, True, TEXT_COLOR)
    rect = label.get_rect(center=(x + w // 2, y + h // 2))
    screen.blit(label, rect)
    return pygame.Rect(x, y, w, h)

def draw_header(screen, font, mouse_pos):
    # Header Background
    header_rect = pygame.Rect(0, 0, WIDTH, HEADER_HEIGHT)
    pygame.draw.rect(screen, HEADER_BG, header_rect)

    # App Title
    title_font = pygame.font.SysFont("Segoe UI", 28, bold=True)
    screen.blit(title_font.render("SmartChess", True, (255, 255, 255)), (25, 15))

    # Buttons layout on right side of header
    btn_w, btn_h = 100, 36
    btn_y = (HEADER_HEIGHT - btn_h) // 2
    r_btn_rect = draw_button(screen, "Restart", WIDTH - btn_w * 2 - 40, btn_y, btn_w, btn_h, font, mouse_pos)
    u_btn_rect = draw_button(screen, "Undo", WIDTH - btn_w - 20, btn_y, btn_w, btn_h, font, mouse_pos)
    return r_btn_rect, u_btn_rect

def draw_right_panel(screen, moves_white, moves_black, offset, current_player):
    panel_rect = pygame.Rect(BOARD_WIDTH, HEADER_HEIGHT, PANEL_WIDTH, BOARD_WIDTH)
    pygame.draw.rect(screen, PANEL_BG, panel_rect)

    # Section 1: Game Info
    info_font = pygame.font.SysFont("Segoe UI", 22, bold=True)
    turn_text = "White to Move" if current_player == "white" else "Black to Move"
    screen.blit(info_font.render("Game Info", True, (255, 255, 255)), (BOARD_WIDTH + 20, HEADER_HEIGHT + 20))
    screen.blit(pygame.font.SysFont("Segoe UI", 18).render(turn_text, True, (180, 220, 255)), (BOARD_WIDTH + 20, HEADER_HEIGHT + 55))

    # Divider
    pygame.draw.line(screen, DIVIDER_COLOR, (BOARD_WIDTH + 20, HEADER_HEIGHT + 95), (WIDTH - 20, HEADER_HEIGHT + 95), 2)

    # Section 2: Moves
    header_font = pygame.font.SysFont("Segoe UI", 22, bold=True)
    screen.blit(header_font.render("Move History", True, (255, 255, 255)), (BOARD_WIDTH + 20, HEADER_HEIGHT + 115))
    
    col_font = pygame.font.SysFont("Segoe UI", 18, italic=True)
    screen.blit(col_font.render("White", True, (200, 200, 200)), (BOARD_WIDTH + 45, HEADER_HEIGHT + 150))
    screen.blit(col_font.render("Black", True, (200, 200, 200)), (BOARD_WIDTH + 155, HEADER_HEIGHT + 150))
    
    # Sub divider
    pygame.draw.line(screen, DIVIDER_COLOR, (BOARD_WIDTH + 20, HEADER_HEIGHT + 180), (WIDTH - 20, HEADER_HEIGHT + 180), 1)

    move_font = pygame.font.SysFont("Segoe UI", 18)
    num_font = pygame.font.SysFont("Segoe UI", 16)
    
    for i in range(len(moves_white)):
        y = HEADER_HEIGHT + 195 + 35 * (i - offset)
        if HEADER_HEIGHT + 180 < y < HEIGHT - 20:
            screen.blit(num_font.render(f"{i+1}.", True, (130, 130, 130)), (BOARD_WIDTH + 15, y + 2))
            screen.blit(move_font.render(moves_white[i], True, (255, 255, 255)), (BOARD_WIDTH + 45, y))
            if i < len(moves_black):
                screen.blit(move_font.render(moves_black[i], True, (190, 190, 190)), (BOARD_WIDTH + 155, y))

def start_screen(screen):
    clock = pygame.time.Clock()
    bg_path = resource_path("assets/background.jpg")
    try:
        bg = pygame.image.load(bg_path).convert()
        bg = pygame.transform.smoothscale(bg, (WIDTH, HEIGHT))
    except Exception:
        bg = pygame.Surface((WIDTH, HEIGHT))
        bg.fill(HEADER_BG)

    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((10, 10, 15, 150))

    title_font = pygame.font.SysFont("Segoe UI", 72, bold=True)
    subtitle_font = pygame.font.SysFont("Segoe UI", 24)
    button_font = pygame.font.SysFont("Segoe UI", 24, bold=True)

    title_text = title_font.render("SMART CHESS", True, (255, 255, 255))
    shadow_text = title_font.render("SMART CHESS", True, (0, 0, 0))
    title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 3 - 20))

    subtitle_text = subtitle_font.render("Play against a powerful AI engine", True, (220, 220, 225))
    subtitle_rect = subtitle_text.get_rect(center=(WIDTH // 2, HEIGHT // 3 + 40))

    button_width, button_height = 240, 60
    button_rect = pygame.Rect(0, 0, button_width, button_height)
    button_rect.center = (WIDTH // 2, HEIGHT // 2 + 100)

    alpha_glow = 0
    glow_dir = 2

    while True:
        mouse_pos = pygame.mouse.get_pos()
        screen.blit(bg, (0, 0))
        screen.blit(overlay, (0, 0))

        screen.blit(shadow_text, (title_rect.x + 4, title_rect.y + 4))
        screen.blit(title_text, title_rect)
        screen.blit(subtitle_text, subtitle_rect)

        is_hover = button_rect.collidepoint(mouse_pos)

        alpha_glow += glow_dir
        if alpha_glow >= 120: glow_dir = -2
        if alpha_glow <= 20: glow_dir = 2

        glow_size = 15 if is_hover else 8
        glow_surf = pygame.Surface((button_width + glow_size*2, button_height + glow_size*2), pygame.SRCALPHA)
        glow_color = (100, 180, 255, alpha_glow if is_hover else alpha_glow // 2)
        pygame.draw.rect(glow_surf, glow_color, glow_surf.get_rect(), border_radius=35)
        screen.blit(glow_surf, (button_rect.x - glow_size, button_rect.y - glow_size))

        button_surface = pygame.Surface((button_width, button_height), pygame.SRCALPHA)
        bg_alpha = 150 if is_hover else 90
        pygame.draw.rect(button_surface, (20, 20, 25, bg_alpha), button_surface.get_rect(), border_radius=30)
        pygame.draw.rect(button_surface, (255, 255, 255, 200), button_surface.get_rect(), width=2, border_radius=30)
        screen.blit(button_surface, button_rect)
        
        label_color = (255, 255, 255) if is_hover else (220, 220, 220)
        label = button_font.render("START GAME", True, label_color)
        label_rect = label.get_rect(center=button_rect.center)
        screen.blit(label, label_rect)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if is_hover:
                    return

        clock.tick(60)

def get_square_under_mouse(pos):
    x, y = pos
    if x >= BOARD_WIDTH or y < HEADER_HEIGHT or y >= HEIGHT:
        return None, None
    return x // SQUARE_SIZE, (y - HEADER_HEIGHT) // SQUARE_SIZE

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("SmartChess GUI")
    clock = pygame.time.Clock()
    btn_font = pygame.font.SysFont("Segoe UI", 18, bold=True)

    start_screen(screen)
    load_images()

    board = ChessBoard()
    history = [copy.deepcopy(board)]
    move_list_white = []
    move_list_black = []
    scroll_offset = 0
    current_player = "white"
    selected_square = None
    legal_targets = []
    game_over = False
    game_message = ""
    last_move = None

    while True:
        mouse_pos = pygame.mouse.get_pos()
        screen.fill(PANEL_BG)
        
        # UI Structure
        restart_btn, undo_btn = draw_header(screen, btn_font, mouse_pos)
        draw_board(screen)
        draw_right_panel(screen, move_list_white, move_list_black, scroll_offset, current_player)

        if last_move:
            from_col, from_row = square_to_coords(last_move[0])
            to_col, to_row = square_to_coords(last_move[1])
            highlight_square(screen, from_col, from_row, LAST_MOVE_COLOR)
            highlight_square(screen, to_col, to_row, LAST_MOVE_COLOR)

        draw_pieces(screen, board)

        if selected_square:
            highlight_square(screen, selected_square[0], selected_square[1])
            draw_move_circles(screen, legal_targets)

        if game_over:
            draw_message(screen, game_message)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if restart_btn.collidepoint(mouse_pos):
                    board = ChessBoard()
                    history = [copy.deepcopy(board)]
                    move_list_white.clear()
                    move_list_black.clear()
                    current_player = "white"
                    selected_square = None
                    game_over = False
                    game_message = ""
                    last_move = None
                    continue

                if undo_btn.collidepoint(mouse_pos) and len(history) > 1:
                    history.pop()
                    board = copy.deepcopy(history[-1])
                    if current_player == "white" and move_list_black:
                        move_list_black.pop()
                    elif current_player == "black" and move_list_white:
                        move_list_white.pop()
                    current_player = "white" if current_player == "black" else "black"
                    selected_square, legal_targets = None, []
                    last_move = None
                    continue

                if game_over:
                    continue

                col, row = get_square_under_mouse(mouse_pos)
                if col is None or row is None or not (0 <= col < 8 and 0 <= row < 8):
                    continue

                if current_player == "white":
                    if selected_square:
                        from_sq = chr(selected_square[0] + ord('a')) + str(8 - selected_square[1])
                        to_sq = chr(col + ord('a')) + str(8 - row)
                        moved = board.move_piece(from_sq, to_sq)
                        selected_square, legal_targets = None, []
                        if moved:
                            move_list_white.append(f"{from_sq}→{to_sq}")
                            history.append(copy.deepcopy(board))
                            last_move = (from_sq, to_sq)
                            state = board.get_game_state("black")
                            if state == "checkmate":
                                game_message = "Checkmate – You Win!"
                                game_over = True
                            elif state == "stalemate":
                                game_message = "Stalemate – It's a draw."
                                game_over = True
                            current_player = "black"
                    else:
                        piece = board.grid[row][col]
                        if piece and piece.color == "white":
                            selected_square = (col, row)
                            legal_moves = piece.get_legal_moves(col, row, board.to_symbol_board())
                            legal_targets = legal_moves

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 4:
                    scroll_offset = max(0, scroll_offset - 1)
                elif event.button == 5:
                    scroll_offset += 1


        if current_player == "black" and not game_over:
            pygame.time.wait(300)
            _, best_move = minimax(board, 2, False)
            if best_move:
                from_sq, to_sq = best_move
                board.move_piece(from_sq, to_sq)
                move_list_black.append(f"{from_sq}→{to_sq}")
                history.append(copy.deepcopy(board))
                last_move = (from_sq, to_sq)
                state = board.get_game_state("white")
                if state == "checkmate":
                    game_message = "Checkmate – AI Wins!"
                    game_over = True
                elif state == "stalemate":
                    game_message = "Stalemate – It's a draw."
                    game_over = True
                current_player = "white"

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
