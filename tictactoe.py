import math


def empty_cells(board):
    pass


def check_winner(board):
    pass


def minimax(board, is_maximizing, alpha, beta, depth):
    result = check_winner(board)
    if result == 'O':   return 10 - depth   # AI wins (prefer faster)
    if result == 'X':   return depth - 10   # Human wins
    if result == 'draw': return 0

    if is_maximizing:
        best = -math.inf
        for i in empty_cells(board):
            board[i] = 'O'
            best = max(best, minimax(board, False, alpha, beta, depth + 1))
            board[i] = None
            alpha = max(alpha, best)
            if beta <= alpha:          # ← Alpha-Beta cut
                break
        return best
    else:
        best = math.inf
        for i in empty_cells(board):
            board[i] = 'X'
            best = min(best, minimax(board, True, alpha, beta, depth + 1))
            board[i] = None
            beta = min(beta, best)
            if beta <= alpha:          # ← Alpha-Beta cut
                break
        return best