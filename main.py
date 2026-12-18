import board
from board import BoardState
import simpleRecursion
import minimax
import alphabeta

MINIMAX_DEPTH: int = 4
ALPHABETA_DEPTH: int = 5


def player_label(player: int) -> str:



    symbol: str = board.SYMBOLS[player]
    return f"Player {player} ({symbol})"


def is_integer_text(text: str) -> bool:


    if len(text) == 0:
        return False
    if text[0] == "-":
        return len(text) > 1 and text[1:].isdigit()
    return text.isdigit()


def prompt_for_move(state: BoardState, player: int) -> int:

    legal_moves: list[int] = board.get_legal_moves(state)
    chosen_col: int = -1
    asking: bool = True

    while asking:
        raw: str = input(
            f"{player_label(player)}, choose a column (0-6) or 'q' to quit: "
        ).strip()

        if raw.lower() == "q" or raw.lower() == "quit":
            chosen_col = -1
            asking = False
        elif is_integer_text(raw):
            try:
                col: int = int(raw)
            except ValueError:
                print(f"Invalid input '{raw}'. Please enter an integer from 0 to 6.")
                continue

            if col < 0 or col >= board.COLS:
                print(f"Column {col} is out of range. Please choose between 0 and 6.")
            elif board.is_legal_move(state, col):
                chosen_col = col
                asking = False
            else:
                print(f"Column {col} is full! Legal columns: {legal_moves}")
        else:
            print(f"Invalid input '{raw}'. Please enter an integer from 0 to 6.")

    return chosen_col


def choose_mode() -> int:
    asking: bool = True
    mode: int = 1
    while asking:
        raw: str = input(
            "Choose mode (1 = 2 Players, 2 = Endgame AI, 3 = Minimax AI, 4 = Alpha-Beta AI): "
        )
        if raw == "1":
            mode = 1
            asking = False
        elif raw == "2":
            mode = 2
            asking = False
        elif raw == "3":
            mode = 3
            asking = False
        elif raw == "4":
            mode = 4
            asking = False
        else:
            print("Invalid input. Please enter 1, 2, 3, or 4.")
    return mode


def play_game(mode: int):

    state: BoardState = board.create_game_state()
    if mode == 2:
        state = simpleRecursion.make_test_state()
        print("Player 1 (X) [Human] vs Player 2 (O) [AI Endgame]")
    elif mode == 3:
        print(f"Player 1 (X) [Human] vs Player 2 (O) [Minimax depth={MINIMAX_DEPTH}]")
    elif mode == 4:
        print(f"Player 1 (X) [Human] vs Player 2 (O) [Alpha-Beta depth={ALPHABETA_DEPTH}]")
    else:
        print("Player 1 (X) vs Player 2 (O)")

    current_player: int = board.PLAYER_1
    game_running: bool = True

    print(board.format_board(state))
    print()

    while game_running:
        col: int = -1
        if mode == 2 and current_player == board.PLAYER_2:
            col = simpleRecursion.choose_move(state, board.PLAYER_2)
        elif mode == 3 and current_player == board.PLAYER_2:
            col = minimax.choose_move(state, board.PLAYER_2, MINIMAX_DEPTH)
        elif mode == 4 and current_player == board.PLAYER_2:
            col = alphabeta.choose_move(state, board.PLAYER_2, ALPHABETA_DEPTH, True)
        else:
            col = prompt_for_move(state, current_player)

        if col == -1:
            print("Game ended by user. Goodbye!")
            game_running = False
        else:
            row: int = board.make_move(state, col, current_player)
            print(
                f"{player_label(current_player)} dropped a piece in column {col} (row {row})."
            )
            print(board.format_board(state))
            print()

            winner: int = board.check_winner(state)
            if winner != board.EMPTY:
                loser: int = board.PLAYER_2
                if winner == board.PLAYER_2:
                    loser = board.PLAYER_1

                print(
                    f"GAME OVER! {player_label(winner)} WINS! ({player_label(loser)} lost.)"
                )

                game_running = False
            elif board.is_draw(state):
                print("GAME OVER! It's a DRAW (board is full).")

                game_running = False
            else:
                if current_player == board.PLAYER_1:
                    current_player = board.PLAYER_2
                else:
                    current_player = board.PLAYER_1


def main():

    keep_playing: bool = True
    while keep_playing:
        mode: int = choose_mode()
        play_game(mode)
        again: str = input("Play again? (y/n): ")
        if again == "y":
            print()
        else:
            print("Thanks for playing Connect-Four!")
            keep_playing = False


main()
