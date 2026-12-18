import time
import board
from board import BoardState
import simpleRecursion
import minimax
import alphabeta


def make_midgame_state() -> BoardState:
    state: BoardState = board.create_game_state()

    moves: list[list[int]] = [
        [3, board.PLAYER_1],
        [2, board.PLAYER_2],
        [3, board.PLAYER_1],
        [4, board.PLAYER_2],
        [2, board.PLAYER_1],
        [3, board.PLAYER_2],
    ]
    for i in range(len(moves)):
        board.make_move(state, moves[i][0], moves[i][1])
    return state


def run_endgame_check():
    state: BoardState = simpleRecursion.make_test_state()
    print("Endgame check (4 empty cells):")

    t0: float = time.perf_counter()
    s_col: int = simpleRecursion.choose_move(state, board.PLAYER_2)
    t1: float = time.perf_counter()
    s_ms: float = (t1 - t0) * 1000.0

    t0 = time.perf_counter()
    m_res: list[int] = minimax.choose_move_with_stats(state, board.PLAYER_2, 4)
    t1 = time.perf_counter()
    m_ms: float = (t1 - t0) * 1000.0

    t0 = time.perf_counter()
    a_res: list[int] = alphabeta.choose_move_with_stats(state, board.PLAYER_2, 4, True)
    t1 = time.perf_counter()
    a_ms: float = (t1 - t0) * 1000.0

    print("simpleRecursion  col=" + str(s_col) + "  time=" + str(round(s_ms, 2)) + "ms")
    print("minimax(d=4)     col=" + str(m_res[0]) + "  score=" + str(m_res[1]) + "  nodes=" + str(m_res[2]) + "  time=" + str(round(m_ms, 2)) + "ms")
    print("alphabeta(d=4)   col=" + str(a_res[0]) + "  score=" + str(a_res[1]) + "  nodes=" + str(a_res[2]) + "  time=" + str(round(a_ms, 2)) + "ms")
    print()


def run_depth_benchmark(depths: list[int]):
    state: BoardState = make_midgame_state()
    print("Midgame board:")
    print(board.format_board(state))
    print()

    for i in range(len(depths)):
        depth: int = depths[i]

        t0: float = time.perf_counter()
        m_res: list[int] = minimax.choose_move_with_stats(state, board.PLAYER_1, depth)
        t1: float = time.perf_counter()
        m_ms: float = (t1 - t0) * 1000.0
        t0 = time.perf_counter()
        ab_plain: list[int] = alphabeta.choose_move_with_stats(state, board.PLAYER_1, depth, False)
        t1 = time.perf_counter()
        ab_plain_ms: float = (t1 - t0) * 1000.0

        t0 = time.perf_counter()
        ab_order: list[int] = alphabeta.choose_move_with_stats(state, board.PLAYER_1, depth, True)
        t1 = time.perf_counter()
        ab_order_ms: float = (t1 - t0) * 1000.0

        speedup_plain: float = 0.0
        if ab_plain_ms > 0.0:
            speedup_plain = m_ms / ab_plain_ms

        speedup_order: float = 0.0
        if ab_order_ms > 0.0:
            speedup_order = m_ms / ab_order_ms

        same_move: bool = m_res[0] == ab_plain[0] and m_res[1] == ab_plain[1]
        same_score: bool = m_res[1] == ab_order[1]

        print("Depth " + str(depth) + ":")
        print("  minimax           col=" + str(m_res[0]) + "  score=" + str(m_res[1]) + "  nodes=" + str(m_res[2]) + "  time=" + str(round(m_ms, 2)) + "ms")
        print(
            "  alphabeta         col=" + str(ab_plain[0]) + "  score=" + str(ab_plain[1]) + "  nodes=" + str(ab_plain[2]) + "  time=" + str(round(ab_plain_ms, 2)) + "ms  speedup=" + str(round(speedup_plain, 1)) + "x  same_move=" + str(same_move)
        )
        print(
            "  alphabeta+order   col=" + str(ab_order[0]) + "  score=" + str(ab_order[1]) + "  nodes=" + str(ab_order[2]) + "  time=" + str(round(ab_order_ms, 2)) + "ms  speedup=" + str(round(speedup_order, 1)) + "x  same_score=" + str(same_score)
        )


def main():
    run_endgame_check()
    run_depth_benchmark([2, 3, 4, 5, 6])


main()
