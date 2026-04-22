from collections import defaultdict

# Board indexing:
# 0 1 2
# 3 4 5
# 6 7 8

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
    (0, 4, 8), (2, 4, 6)              # diagonals
]

def has_win(board, player):
    return any(all(board[i] == player for i in line) for line in WIN_LINES)

def all_symmetries(board):
    """
    Returns the 8 symmetries of a 3x3 board:
    4 rotations + 4 reflections.
    """
    index_maps = [
        (0, 1, 2, 3, 4, 5, 6, 7, 8),  # identity
        (6, 3, 0, 7, 4, 1, 8, 5, 2),  # rotate 90
        (8, 7, 6, 5, 4, 3, 2, 1, 0),  # rotate 180
        (2, 5, 8, 1, 4, 7, 0, 3, 6),  # rotate 270
        (2, 1, 0, 5, 4, 3, 8, 7, 6),  # reflect vertical
        (6, 7, 8, 3, 4, 5, 0, 1, 2),  # reflect horizontal
        (0, 3, 6, 1, 4, 7, 2, 5, 8),  # reflect main diagonal
        (8, 5, 2, 7, 4, 1, 6, 3, 0),  # reflect anti-diagonal
    ]
    return [''.join(board[i] for i in mapping) for mapping in index_maps]

def canonical(board):
    """
    Pick one canonical representative for a symmetry class.
    Lexicographically smallest works fine.
    """
    return min(all_symmetries(board))

def board_string(board):
    rows = [board[i:i+3] for i in range(0, 9, 3)]
    return "\n".join(" ".join(c if c != "." else "-" for c in row) for row in rows)

def enumerate_unique_states():
    """
    Generates all reachable states by legal play,
    grouping symmetric boards together.
    """
    unique_by_move = defaultdict(set)

    def dfs(board, x_turn, move_number):
        unique_by_move[move_number].add(canonical(board))

        # Stop if game already ended or board full
        if has_win(board, 'X') or has_win(board, 'O') or move_number == 9:
            return

        player = 'X' if x_turn else 'O'

        for i in range(9):
            if board[i] == '.':
                new_board = board[:i] + player + board[i+1:]
                dfs(new_board, not x_turn, move_number + 1)

    dfs("." * 9, True, 0)
    return unique_by_move

def main():
    unique_by_move = enumerate_unique_states()

    print("Unique tic-tac-toe states after each move")
    print("(counting rotations/reflections as the same)\n")

    for move in range(10):
        states = unique_by_move[move]
        print(f"Move {move}: {len(states)} unique states")

    print("\nExamples after move 1:")
    for i, state in enumerate(sorted(unique_by_move[1]), start=1):
        print(f"\nState {i}:")
        print(board_string(state))

if __name__ == "__main__":
    main()