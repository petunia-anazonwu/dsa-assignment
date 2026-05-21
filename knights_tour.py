import random

def create_board(size=8):
    """Creates an empty 8x8 chessboard filled with 0s."""
    return [[0 for _ in range(size)] for _ in range(size)]

def print_board(board):
    """Displays the chessboard clearly in the console."""
    for row in board:
        print(" ".join(f"{cell:2d}" for cell in row))
    print()

def is_valid_move(x, y, board):
    """Checks if a move is inside the board and the square is unvisited."""
    return 0 <= x < 8 and 0 <= y < 8 and board[x][y] == 0

def get_knight_moves(x, y):
    """Returns all 8 possible movements for a chess knight."""
    move_x = [2, 1, -1, -2, -2, -1, 1, 2]
    move_y = [1, 2, 2, 1, -1, -2, -2, -1]
    return [(x + move_x[i], y + move_y[i]) for i in range(8)]

def is_closed_tour(end_x, end_y, start_x, start_y):
    """Checks if the knight can step from the end position back to the start."""
    for nx, ny in get_knight_moves(end_x, end_y):
        if (nx, ny) == (start_x, start_y):
            return True
    return False

def KnightsTourLasVegas(startingPosition: tuple[int, int]) -> tuple[bool, list[list[int]]]:
    """Runs the Knight's Tour using random selection (Las Vegas)."""
    board = create_board(8)
    x, y = startingPosition
    board[x][y] = 1 
    
    for step in range(2, 65):
        valid_moves = [(nx, ny) for nx, ny in get_knight_moves(x, y) if is_valid_move(nx, ny, board)]
        
        if not valid_moves:
            return (False, board)
            
        x, y = random.choice(valid_moves)
        board[x][y] = step
        
    success = is_closed_tour(x, y, startingPosition[0], startingPosition[1])
    return (success, board)

def KnightsTourBacktracking(startingPosition: tuple[int, int]) -> tuple[bool, list[list[int]]]:
    """Runs the Knight's Tour systematically using recursion and backtracking."""
    board = create_board(8)
    sx, sy = startingPosition
    board[sx][sy] = 1
    
    def solve(x, y, move_count):
        if move_count == 65:
            return is_closed_tour(x, y, sx, sy)
            
        for nx, ny in get_knight_moves(x, y):
            if is_valid_move(nx, ny, board):
                board[nx][ny] = move_count
                if solve(nx, ny, move_count + 1):
                    return True
                board[nx][ny] = 0 # Undo move (Backtrack)
        return False

    success = solve(sx, sy, 2)
    return (success, board)

def run_experiment():
    """Runs Las Vegas 10,000 times to calculate the precise success rate."""
    success_count = 0
    total_runs = 10000
    for _ in range(total_runs):
        success, _ = KnightsTourLasVegas((0, 0))
        if success:
            success_count += 1
    rate = (success_count / total_runs) * 100
    print(f"Executed 10,000 runs. Successful closed tours: {success_count}")
    print(f"Las Vegas Success Rate: {rate}%")

def main():
    while True:
        print("\n=== KNIGHT'S TOUR ASSIGNMENT MENU ===")
        print("1. Display an Empty Chessboard")
        print("2. Run Backtracking Algorithm")
        print("3. Run Las Vegas Algorithm")
        print("4. Run 10,000 Las Vegas Experiment (For Report Question E)")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == '5':
            print("Exiting program.")
            break
        elif choice == '1':
            print("\nEmpty Chessboard Visualization:")
            print_board(create_board(8))
            continue
        elif choice == '4':
            print("\nRunning 10,000 simulations... please wait...")
            run_experiment()
            continue
        elif choice not in ['2', '3']:
            print("Invalid selection. Please type a number between 1 and 5.")
            continue
            
        try:
            row = int(input("Enter starting row index (0-7): "))
            col = int(input("Enter starting column index (0-7): "))
            if not (0 <= row < 8 and 0 <= col < 8):
                print("Error: Matrix indices must be between 0 and 7.")
                continue
        except ValueError:
            print("Error: You must enter whole numbers.")
            continue
            
        start = (row, col)
        if choice == '2':
            print("\nRunning Backtracking... (Finding a closed tour from this position can take time)")
            success, result_board = KnightsTourBacktracking(start)
        else:
            print("\nRunning Las Vegas...")
            success, result_board = KnightsTourLasVegas(start)
            
        print(f"\nFinal Visualizer (Tour Successful: {success})")
        print_board(result_board)

if __name__ == "__main__":
    main()