# Practical 4: Minimax and Alpha-Beta Pruning on Tic-Tac-Toe
EMPTY = " "
BOARD = ["X", EMPTY, EMPTY, EMPTY, "O", EMPTY, EMPTY, EMPTY, EMPTY]
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for a,c,d in LINES:
        if b[a] != EMPTY and b[a] == b[c] == b[d]: return b[a]
    return "Draw" if EMPTY not in b else None

def minimax(b, is_max, stats):
    stats[0] += 1
    w = winner(b)
    if w == "X": return 10
    if w == "O": return -10
    if w == "Draw": return 0
    best = -999 if is_max else 999
    for i in range(9):
        if b[i] == EMPTY:
            b[i] = "X" if is_max else "O"
            val = minimax(b, not is_max, stats)
            b[i] = EMPTY
            best = max(best, val) if is_max else min(best, val)
    return best

def alphabeta(b, is_max, alpha, beta, stats):
    stats[0] += 1
    w = winner(b)
    if w == "X": return 10
    if w == "O": return -10
    if w == "Draw": return 0
    best = -999 if is_max else 999
    for i in range(9):
        if b[i] == EMPTY:
            b[i] = "X" if is_max else "O"
            val = alphabeta(b, not is_max, alpha, beta, stats)
            b[i] = EMPTY
            if is_max:
                best = max(best, val); alpha = max(alpha, best)
            else:
                best = min(best, val); beta = min(beta, best)
            if alpha >= beta:
                stats[1] += 1
                break
    return best

def best_move(original, use_ab):
    b = list(original); stats = [0, 0]; best = -999; move = None
    for i in range(9):
        if b[i] == EMPTY:
            b[i] = "X"
            value = alphabeta(b, False, -999, 999, stats) if use_ab else minimax(b, False, stats)
            b[i] = EMPTY
            if value > best: best, move = value, i
    return move, best, stats

if __name__ == "__main__":
    print("Initial board:")
    for r in range(3): print(" | ".join(x if x != EMPTY else "." for x in BOARD[r*3:r*3+3]))
    m = best_move(BOARD, False); a = best_move(BOARD, True)
    print("Minimax: square", m[0], "value", m[1], "nodes", m[2][0])
    print("Alpha-Beta: square", a[0], "value", a[1], "nodes", a[2][0], "cuts", a[2][1])
    print("Both methods return the same optimal value; alpha-beta prunes branches.")
