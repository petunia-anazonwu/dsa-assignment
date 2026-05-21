import random

def create_board(size=8):
    """Creates an empty 8x8 chessboard initialized with zeros."""
    return [[0 for _ in range(size)] for _ in range(size)]

def print_board(board):
    """Prints the matrix neatly formatted to the console terminal."""
    for row in board:
        print(" ".join(f"{cell:2d}" for cell in row))
    print()

def get_valid_moves(pos, board):
    """Finds all open valid L-shaped knight moves from the current position."""
    r, c = pos
    move_offsets = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
    valid = []
    for dr, dc in move_offsets:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 8 and 0 <= nc < 8 and board[nr][nc] == 0:
            valid.append((nr, nc))
    return valid

def KnightsTourLasVegas(startingPosition):
    """Solves the Knight's Tour randomly via the Las Vegas approach."""
    board = create_board()
    r, c = startingPosition
    board[r][c] = 1
    curr = startingPosition
    
    for step in range(2, 65):
        moves = get_valid_moves(curr, board)
        if not moves:
            return False, board
        curr = random.choice(moves)
        board[curr][0] = step # Keeps track of path array index
        board[curr[0]][curr[1]] = step
    
    # Check if closed
    for dr, dc in [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]:
        if (curr[0] + dr, curr[1] + dc) == startingPosition:
            return True, board
    return False, board

def KnightsTourBacktracking(startingPosition):
    """Solves the Knight's Tour systematically using deterministic Backtracking."""
    board = create_board()
    r, c = startingPosition
    board[r][c] = 1
    offsets = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]

    def solve(curr_r, curr_c, move_count):
        if move_count == 65:
            for dr, dc in offsets:
                if (curr_r + dr, curr_c + dc) == startingPosition:
                    return True
            return False
        
        # Warnsdorff Heuristic Optimization
        moves = []
        for dr, dc in offsets:
            nr, nc = curr_r + dr, curr_c + dc
            if 0 <= nr < 8 and 0 <= nc < 8 and board[nr][nc] == 0:
                onward = len(get_valid_moves((nr, nc), board))
                moves.append((onward, nr, nc))
        moves.sort()

        for _, nr, nc in moves:
            board[nr][nc] = move_count
            if solve(nr, nc, move_count + 1):
                return True
            board[nr][nc] = 0
        return False

    success = solve(r, c, 2)
    return success, board

def main():
    print("=========================================")
    print("RUNNING KNIGHT'S TOUR ANALYSIS TOOL")
    print("=========================================")
    start_pos = (0, 0)
    print(f"Starting Position: {start_pos}\n")
    
    print("Running Backtracking Strategy...")
    success_bt, board_bt = KnightsTourBacktracking(start_pos)
    print(f"Result -> Success: {success_bt}")
    print_board(board_bt)
    
    print("Running Las Vegas Strategy...")
    success_lv, board_lv = KnightsTourLasVegas(start_pos)
    print(f"Result -> Success: {success_lv}")
    print_board(board_lv)

if __name__ == "__main__":
    main()
