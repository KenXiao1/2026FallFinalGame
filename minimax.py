import board
from board import BoardState
import heuristic
import simpleRecursion


def score_computer_turn(state: BoardState, ai_player: int, depth: int, nodes: list[int]) -> int:
    """
    >>> s = simpleRecursion.make_test_state()
    >>> nodes = [0]
    >>> score_computer_turn(s, board.PLAYER_2, 4, nodes) > 0
    True
    """
    nodes[0] = nodes[0] + 1
    opp: int = simpleRecursion.get_opponent(ai_player)
    winner: int = board.check_winner(state)

    if winner == ai_player:
        return heuristic.WIN_SCORE + depth
    elif winner == opp:
        return heuristic.LOSS_SCORE - depth
    elif board.is_draw(state):
        return 0
    elif depth == 0:
        return heuristic.evaluate_board(state, ai_player)

    best_score: int = -heuristic.INF
    legal_moves: list[int] = board.get_legal_moves(state)
    for i in range(len(legal_moves)):
        col: int = legal_moves[i]
        board.make_move(state, col, ai_player)
        score: int = score_opponent_turn(state, ai_player, depth - 1, nodes)
        board.undo_move(state, col)
        if score > best_score:
            best_score = score
    return best_score


def score_opponent_turn(state: BoardState, ai_player: int, depth: int, nodes: list[int]) -> int:
    """
    >>> s = simpleRecursion.make_test_state()
    >>> nodes = [0]
    >>> score_opponent_turn(s, board.PLAYER_1, 4, nodes) < 0
    True
    """
    nodes[0] = nodes[0] + 1
    opp: int = simpleRecursion.get_opponent(ai_player)
    winner: int = board.check_winner(state)

    if winner == ai_player:
        return heuristic.WIN_SCORE + depth
    elif winner == opp:
        return heuristic.LOSS_SCORE - depth
    elif board.is_draw(state):
        return 0
    elif depth == 0:
        return heuristic.evaluate_board(state, ai_player)

    worst_score: int = heuristic.INF
    legal_moves: list[int] = board.get_legal_moves(state)
    for i in range(len(legal_moves)):
        col: int = legal_moves[i]
        board.make_move(state, col, opp)
        score: int = score_computer_turn(state, ai_player, depth - 1, nodes)
        board.undo_move(state, col)
        if score < worst_score:
            worst_score = score
    return worst_score


def choose_move_with_stats(state: BoardState, ai_player: int, depth: int) -> list[int]:
    """
    >>> s = simpleRecursion.make_test_state()
    >>> res = choose_move_with_stats(s, board.PLAYER_2, 4)
    >>> res[0]
    3
    >>> res[2] > 0
    True
    """
    legal_moves: list[int] = board.get_legal_moves(state)
    if len(legal_moves) == 0:
        return [-1, 0, 0]

    work_state: BoardState = board.copy_state(state)
    nodes: list[int] = [1]
    best_col: int = legal_moves[0]
    best_score: int = -heuristic.INF

    for i in range(len(legal_moves)):
        col: int = legal_moves[i]
        board.make_move(work_state, col, ai_player)
        score: int = score_opponent_turn(work_state, ai_player, depth - 1, nodes)
        board.undo_move(work_state, col)
        if score > best_score:
            best_score = score
            best_col = col

    return [best_col, best_score, nodes[0]]


def choose_move(state: BoardState, ai_player: int, depth: int) -> int:
    """
    >>> s = simpleRecursion.make_test_state()
    >>> choose_move(s, board.PLAYER_2, 4)
    3
    >>> choose_move(s, board.PLAYER_1, 4)
    3
    >>> choose_move(board.create_game_state(), board.PLAYER_1, 3)
    3
    """
    res: list[int] = choose_move_with_stats(state, ai_player, depth)
    return res[0]


def _test():
    import doctest

    result = doctest.testmod()
    if result[0] == 0:
        print("Wahoo! Passed all", result[1], __file__.split("/")[-1], "tests!")
    else:
        print("Rats!")


if __name__ == "__main__":
    _test()
