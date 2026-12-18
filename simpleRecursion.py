import board
from board import BoardState


def get_opponent(player: int) -> int:
    """
    >>> (get_opponent(board.PLAYER_1), get_opponent(board.PLAYER_2))
    (2, 1)
    """
    if player == board.PLAYER_1:
        return board.PLAYER_2
    else:
        return board.PLAYER_1


def make_test_state() -> BoardState:
    """
    >>> s = make_test_state()
    >>> (board.check_winner(s), len(board.get_legal_moves(s)))
    (0, 4)
    >>> s[0]
    [2, 2, 2, 0, 0, 0, 0]
    """
    state: BoardState = [
        [2, 2, 2, 0, 0, 0, 0],
        [1, 2, 1, 2, 1, 2, 1],
        [2, 1, 2, 1, 2, 1, 2],
        [2, 1, 2, 1, 2, 1, 2],
        [1, 2, 1, 2, 1, 2, 1],
        [1, 2, 1, 2, 1, 2, 1],
    ]
    return state


def score_computer_turn(state: BoardState, ai_player: int) -> int:
    """
    >>> s = make_test_state()
    >>> (score_computer_turn(s, board.PLAYER_2), score_computer_turn(s, board.PLAYER_1))
    (1, 0)
    """
    opp: int = get_opponent(ai_player)
    winner: int = board.check_winner(state)

    if winner == ai_player:
        return 1
    elif winner == opp:
        return -1
    elif board.is_draw(state):
        return 0

    best_score: int = -2
    for col in board.get_legal_moves(state):
        next_state: BoardState = board.copy_state(state)
        r: int = board.make_move(next_state, col, ai_player)

        score: int = score_opponent_turn(next_state, ai_player)
        if score > best_score:
            best_score = score
    return best_score


def score_opponent_turn(state: BoardState, ai_player: int) -> int:
    """
    >>> s = make_test_state()
    >>> (score_opponent_turn(s, board.PLAYER_1), score_opponent_turn(s, board.PLAYER_2))
    (-1, 0)
    """
    opp: int = get_opponent(ai_player)
    winner: int = board.check_winner(state)

    if winner == ai_player:
        return 1
    elif winner == opp:
        return -1
    elif board.is_draw(state):
        return 0

    worst_score: int = 2
    for col in board.get_legal_moves(state):
        next_state: BoardState = board.copy_state(state)
        r: int = board.make_move(next_state, col, opp)
        score: int = score_computer_turn(next_state, ai_player)
        if score < worst_score:
            worst_score = score
    return worst_score


def choose_move(state: BoardState, ai_player: int) -> int:
    """
    >>> s = make_test_state()
    >>> choose_move(s, board.PLAYER_2)
    3
    >>> choose_move(s, board.PLAYER_1)
    3
    """

    legal_moves: list[int] = board.get_legal_moves(state)
    if len(legal_moves) == 0:
        return -1

    best_col: int = legal_moves[0]
    best_score: int = -2
    for col in legal_moves:
        next_state: BoardState = board.copy_state(state)
        r: int = board.make_move(next_state, col, ai_player)
        score: int = score_opponent_turn(next_state, ai_player)

        if score > best_score:
            best_score = score
            best_col = col
    return best_col

def fetchWinningMove (state: BoardState, player: int) -> int:
    """
    This function returns -1 if nothing exists, or else returns the column that wins immediately.

    >>> s = board.create_game_state()
    >>> find_winning_move(s, board.PLAYER_1)
    -1
    >>> r = board.make_move(s, 0, board.PLAYER_1)
    >>> r = board.make_move(s, 1, board.PLAYER_1)
    >>> r = board.make_move(s, 2, board.PLAYER_1)
    >>> before = board.copy_state(s)
    >>> find_winning_move(s, board.PLAYER_1)
    3
    >>> s == before
    True
    """
    for column in board.get_legal_moves(state):
        nextState: BoardState = board.copy_state(state)
        board.make_move(nextState, column, player)
        if board.check_winner(nextState) == player:
            return column
    return -1

def _test():
    import doctest

    result = doctest.testmod()
    if result[0] == 0:
        print("Wahoo! Passed all", result[1], __file__.split("/")[-1], "tests!")
    else:
        print("Rats!")


if __name__ == "__main__":
    _test()
