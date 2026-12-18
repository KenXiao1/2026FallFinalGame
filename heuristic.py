import board
from board import BoardState
import simpleRecursion

WIN_SCORE: int = 100000
LOSS_SCORE: int = -100000
INF: int = 1000000


def evaluate_window(window: list[int], ai_player: int) -> int:
    """
    >>> evaluate_window([1, 1, 1, 0], 1)
    50
    >>> evaluate_window([2, 2, 2, 0], 1)
    -80
    >>> evaluate_window([1, 1, 0, 0], 1)
    10
    >>> evaluate_window([1, 2, 0, 0], 1)
    0
    """
    opp: int = simpleRecursion.get_opponent(ai_player)
    ai_count: int = 0
    opp_count: int = 0
    empty_count: int = 0

    for i in range(len(window)):
        cell: int = window[i]
        if cell == ai_player:
            ai_count = ai_count + 1
        elif cell == opp:
            opp_count = opp_count + 1
        else:
            empty_count = empty_count + 1

    score: int = 0
    if ai_count == 4:
        score = score + 1000
    elif ai_count == 3 and empty_count == 1:
        score = score + 50
    elif ai_count == 2 and empty_count == 2:
        score = score + 10

    if opp_count == 4:
        score = score - 1000
    elif opp_count == 3 and empty_count == 1:
        score = score - 80
    elif opp_count == 2 and empty_count == 2:
        score = score - 10

    return score


def evaluate_board(state: BoardState, ai_player: int) -> int:
    """
    >>> evaluate_board(board.create_game_state(), board.PLAYER_1)
    0
    >>> s1 = board.create_game_state()
    >>> r = board.make_move(s1, 3, board.PLAYER_1)
    >>> s2 = board.create_game_state()
    >>> r = board.make_move(s2, 0, board.PLAYER_1)
    >>> evaluate_board(s1, board.PLAYER_1) > evaluate_board(s2, board.PLAYER_1)
    True
    """
    opp: int = simpleRecursion.get_opponent(ai_player)
    score: int = 0

    # center
    center_col: int = board.COLS // 2
    for r in range(board.ROWS):
        if state[r][center_col] == ai_player:
            score = score + 6
        elif state[r][center_col] == opp:
            score = score - 6

    # horizontal
    for r in range(board.ROWS):
        for c in range(board.COLS - 3):
            window: list[int] = [state[r][c], state[r][c + 1], state[r][c + 2], state[r][c + 3]]
            score = score + evaluate_window(window, ai_player)

    # vertical
    for r in range(board.ROWS - 3):
        for c in range(board.COLS):
            window = [state[r][c], state[r + 1][c], state[r + 2][c], state[r + 3][c]]
            score = score + evaluate_window(window, ai_player)

    # diagonal
    for r in range(board.ROWS - 3):
        for c in range(board.COLS - 3):
            window = [state[r][c], state[r + 1][c + 1], state[r + 2][c + 2], state[r + 3][c + 3]]
            score = score + evaluate_window(window, ai_player)

    # anti-diagonal
    for r in range(3, board.ROWS):
        for c in range(board.COLS - 3):
            window = [state[r][c], state[r - 1][c + 1], state[r - 2][c + 2], state[r - 3][c + 3]]
            score = score + evaluate_window(window, ai_player)

    return score


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("heuristic.py doctests done")
