import board
from board import BoardState
import heuristic
import minimax
import simpleRecursion

CENTER_ORDER: list[int] = [3, 2, 4, 1, 5, 0, 6]


def get_moves(state: BoardState, use_ordering: bool) -> list[int]:
    """
    >>> get_moves(board.create_game_state(), True)
    [3, 2, 4, 1, 5, 0, 6]
    >>> get_moves(board.create_game_state(), False)
    [0, 1, 2, 3, 4, 5, 6]
    """

    if use_ordering:
        moves: list[int] = []
        for i in range(len(CENTER_ORDER)):
            col: int = CENTER_ORDER[i]
            if board.is_legal_move(state, col):
                moves.append(col)
        return moves

    
    else:
        return board.get_legal_moves(state)


def score_computer_turn(
    state: BoardState,
    ai_player: int,
    depth: int,
    alpha: int,
    beta: int,
    use_ordering: bool,
    nodes: list[int],
) -> int:
    """
    >>> s = simpleRecursion.make_test_state()
    >>> nodes = [0]
    >>> score_computer_turn(s, board.PLAYER_2, 4, -heuristic.INF, heuristic.INF, True, nodes) > 0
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
    legal_moves: list[int] = get_moves(state, use_ordering)
    i: int = 0
    searching: bool = True
    while i < len(legal_moves) and searching:
        col: int = legal_moves[i]
        board.make_move(state, col, ai_player)
        score: int = score_opponent_turn(
            state, ai_player, depth - 1, alpha, beta, use_ordering, nodes
        )
        board.undo_move(state, col)
        if score > best_score:
            best_score = score
        if best_score > alpha:
            alpha = best_score
        if alpha >= beta:
            searching = False
        i = i + 1
    return best_score


def score_opponent_turn(
    state: BoardState,
    ai_player: int,
    depth: int,
    alpha: int,
    beta: int,
    use_ordering: bool,
    nodes: list[int],
) -> int:
    """
    >>> s = simpleRecursion.make_test_state()
    >>> nodes = [0]
    >>> score_opponent_turn(s, board.PLAYER_1, 4, -heuristic.INF, heuristic.INF, True, nodes) < 0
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

    legal_moves: list[int] = get_moves(state, use_ordering)
    i: int = 0
    searching: bool = True
    while i < len(legal_moves) and searching:
        col: int = legal_moves[i]
        board.make_move(state, col, opp)
        score: int = score_computer_turn(
            state, ai_player, depth - 1, alpha, beta, use_ordering, nodes
        )
        board.undo_move(state, col)
        if score < worst_score:
            worst_score = score
        if worst_score < beta:
            beta = worst_score
        if alpha >= beta:
            searching = False
        i = i + 1
    return worst_score


def choose_move_with_stats(state: BoardState, ai_player: int, depth: int, use_ordering: bool) -> list[int]:
    
    
    """
    >>> s = board.create_game_state()
    >>> r = board.make_move(s, 3, board.PLAYER_1)
    >>> r = board.make_move(s, 2, board.PLAYER_2)
    >>> m = minimax.choose_move_with_stats(s, board.PLAYER_1, 4)
    >>> a = choose_move_with_stats(s, board.PLAYER_1, 4, False)
    >>> (m[0] == a[0], m[1] == a[1], a[2] < m[2])
    (True, True, True)
    """


    legal_moves: list[int] = get_moves(state, use_ordering)
    if len(legal_moves) == 0:
        return [-1, 0, 0]

    work_state: BoardState = board.copy_state(state)
    nodes: list[int] = [1]
    alpha: int = -heuristic.INF
    beta: int = heuristic.INF
    best_col: int = legal_moves[0]
    best_score: int = -heuristic.INF

    i: int = 0
    searching: bool = True
    while i < len(legal_moves) and searching:
        col: int = legal_moves[i]
        board.make_move(work_state, col, ai_player)

        score: int = score_opponent_turn(work_state, ai_player, depth - 1, alpha, beta, use_ordering, nodes)
        
        board.undo_move(work_state, col)
        if score > best_score:
            best_score = score
            best_col = col
        if best_score > alpha:
            alpha = best_score
        if alpha >= beta:
            searching = False
        i = i + 1

    return [best_col, best_score, nodes[0]]


def choose_move(state: BoardState, ai_player: int, depth: int, use_ordering: bool = True) -> int:
    """
    >>> s = simpleRecursion.make_test_state()
    >>> choose_move(s, board.PLAYER_2, 4, True)
    3
    >>> choose_move(s, board.PLAYER_1, 4, True)
    3
    >>> choose_move(board.create_game_state(), board.PLAYER_1, 4, True)
    3
    """
    res: list[int] = choose_move_with_stats(state, ai_player, depth, use_ordering)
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
