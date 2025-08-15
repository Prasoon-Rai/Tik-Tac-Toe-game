def minimax(board, depth, is_maximizing, check_win, is_board_full, mark_square, available_square, BOARD_ROWS, BOARD_COLS):
    if check_win('X'):
        return -1
    elif check_win('O'):
        return 1
    elif is_board_full():
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if available_square(row, col):
                    mark_square(row, col, 'O')
                    score = minimax(board, depth + 1, False, check_win, is_board_full, mark_square, available_square, BOARD_ROWS, BOARD_COLS)
                    mark_square(row, col, None)
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if available_square(row, col):
                    mark_square(row, col, 'X')
                    score = minimax(board, depth + 1, True, check_win, is_board_full, mark_square, available_square, BOARD_ROWS, BOARD_COLS)
                    mark_square(row, col, None)
                    best_score = min(score, best_score)
        return best_score

def best_move(board, check_win, is_board_full, mark_square, available_square, BOARD_ROWS, BOARD_COLS):
    best_score = -float('inf')
    move = (-1, -1)
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if available_square(row, col):
                mark_square(row, col, 'O')
                score = minimax(board, 0, False, check_win, is_board_full, mark_square, available_square, BOARD_ROWS, BOARD_COLS)
                mark_square(row, col, None)
                if score > best_score:
                    best_score = score
                    move = (row, col)
    return move