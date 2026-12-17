import board
from board import BoardState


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
        )

        if raw.lower() == "q" or raw.lower() == "quit":
            chosen_col = -1
            asking = False
        elif is_integer_text(raw):
            col: int = int(raw)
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


def play_game() -> None:

    state: BoardState = board.create_game_state()
    current_player: int = board.PLAYER_1
    game_running: bool = True

    print("Player 1 (X) vs Player 2 (O)")

    print(board.format_board(state))
    print()

    while game_running:
        col: int = prompt_for_move(state, current_player)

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
        play_game()
        again: str = input("Play again? (y/n): ")
        if again == "y":
            print()
        else:
            print("Thanks for playing Connect-Four!")
            keep_playing = False


main()
