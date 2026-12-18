BoardState = list[list[int]]

ROWS: int = 6
COLS: int = 7

EMPTY: int = 0
PLAYER_1: int = 1
PLAYER_2: int = 2

SYMBOLS: dict[int, str] = {
    EMPTY: ".",
    PLAYER_1: "X",
    PLAYER_2: "O",
}


def create_game_state() -> BoardState:
    """

    Row 0 is the top of the board; row ROWS - 1 is the bottom.

    >>> s = create_game_state()
    >>> (len(s), len(s[0]), s[0][0])
    (6, 7, 0)
    """
    board: BoardState = []
    for i in range(ROWS):
        row: list[int] = []
        for j in range(COLS):
            row.append(EMPTY)
        board.append(row)
    return board


def copy_state(state: BoardState) -> BoardState:
    """
    >>> s = create_game_state()
    >>> c = copy_state(s)
    >>> r = make_move(c, 0, PLAYER_1)
    >>> s[5][0] == EMPTY and c[5][0] == PLAYER_1
    True
    """
    copied: BoardState = []
    for r in range(ROWS):
        new_row: list[int] = []
        for c in range(COLS):
            new_row.append(state[r][c])
        copied.append(new_row)
    return copied


def is_legal_move(state: BoardState, col: int) -> bool:
    """
    >>> s = create_game_state()
    >>> (is_legal_move(s, 0), is_legal_move(s, -1), is_legal_move(s, 7))
    (True, False, False)
    >>> for i in range(ROWS): r = make_move(s, 0, PLAYER_1)
    >>> is_legal_move(s, 0)
    False
    """
    if col < 0 or col >= COLS:
        return False
    return state[0][col] == EMPTY


def get_legal_moves(state: BoardState) -> list[int]:
    """


    >>> s = create_game_state()
    >>> get_legal_moves(s)
    [0, 1, 2, 3, 4, 5, 6]
    """
    legal_cols: list[int] = []
    for col in range(COLS):
        if is_legal_move(state, col):
            legal_cols.append(col)
    return legal_cols


def make_move(state: BoardState, col: int, player: int) -> int:
    """

    >>> s = create_game_state()
    >>> (make_move(s, 3, PLAYER_1), make_move(s, 3, PLAYER_2), make_move(s, -1, PLAYER_1))
    (5, 4, -1)
    """
    if player != PLAYER_1 and player != PLAYER_2:
        return -1
    elif is_legal_move(state, col):
        row: int = ROWS - 1
        while row >= 0 and state[row][col] != EMPTY:
            row = row - 1

        if row < 0:
            return -1

        else:
            assert state[row][col] == EMPTY
            state[row][col] = player
            assert state[row][col] == player
            return row
    else:
        return -1


def undo_move(state: BoardState, col: int) -> int:
    """

    >>> s = create_game_state()
    >>> undo_move(s, 3)
    -1

    >>> r = make_move(s, 0, PLAYER_1) 
    >>> before = copy_state(s)
    >>> r = make_move(s, 3, PLAYER_1)
    >>> (undo_move(s, 3), s[5][3])
    (5, 0)
    >>> s == before
    True

    """
    if col < 0 or col >= COLS:
        return -1

    row: int = 0
    while row < ROWS and state[row][col] == EMPTY:
        row = row + 1

    if row >= ROWS:
        return -1

    state[row][col] = EMPTY
    return row


def check_winner(state: BoardState) -> int:
    """
    >>> s = create_game_state()
    >>> check_winner(s)
    0
    >>> for c in range(4): r = make_move(s, c, PLAYER_1)
    >>> check_winner(s)
    1
    >>> s = create_game_state()
    >>> for i in range(4): r = make_move(s, 2, PLAYER_2)
    >>> check_winner(s)
    2
    >>> s = create_game_state()
    >>> for i in range(4): s[5 - i][i] = PLAYER_1
    >>> check_winner(s)
    1

    >>> s = create_game_state()
    >>> for i in range(4): s[i][i] = PLAYER_2
    >>> check_winner(s)
    2
    """

    for r in range(ROWS):
        for c in range(COLS - 3):
            piece: int = state[r][c]
            if (
                piece != EMPTY
                and piece == state[r][c + 1]
                and piece == state[r][c + 2]
                and piece == state[r][c + 3]
            ):
                return piece

    # vertical
    for r in range(ROWS - 3):
        for c in range(COLS):
            piece = state[r][c]
            if (
                piece != EMPTY
                and piece == state[r + 1][c]
                and piece == state[r + 2][c]
                and piece == state[r + 3][c]
            ):
                return piece

    # diagonal
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            piece = state[r][c]
            if (
                piece != EMPTY
                and piece == state[r + 1][c + 1]
                and piece == state[r + 2][c + 2]
                and piece == state[r + 3][c + 3]
            ):
                return piece

    # another diagonal
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            piece = state[r][c]
            if (
                piece != EMPTY
                and piece == state[r - 1][c + 1]
                and piece == state[r - 2][c + 2]
                and piece == state[r - 3][c + 3]
            ):
                return piece

    return EMPTY


def is_draw(state: BoardState) -> bool:
    """

    >>> is_draw(create_game_state())
    False
    >>> draw_board = [[1, 1, 2, 1, 1, 2, 1], [2, 2, 1, 2, 2, 1, 2]] * 3
    >>> is_draw(draw_board)
    True
    """
    return len(get_legal_moves(state)) == 0 and check_winner(state) == EMPTY


def is_game_over(state: BoardState) -> bool:
    """
    >>> s = create_game_state()
    >>> is_game_over(s)
    False
    >>> for c in range(4): r = make_move(s, c, PLAYER_1)
    >>> is_game_over(s)
    True
    """
    return check_winner(state) != EMPTY or is_draw(state)


def format_board(state: BoardState) -> str:
    """
    >>> s = create_game_state()
    >>> r = make_move(s, 3, PLAYER_1)
    >>> format_board(s).splitlines()[-1]
    '. . . X . . .'
    """
    lines: list[str] = ["0 1 2 3 4 5 6"]
    for row in state:
        line: str = ""
        for j in range(len(row)):
            line = line + SYMBOLS[row[j]]
            if j < len(row) - 1:
                line = line + " "
        lines.append(line)
    result: str = ""
    for i in range(len(lines)):
        result = result + lines[i]
        if i < len(lines) - 1:
            result = result + "\n"
    return result


def _test():
    import doctest

    result = doctest.testmod()
    if result[0] == 0:
        print("Wahoo! Passed all", result[1], __file__.split("/")[-1], "tests!")
    else:
        print("Rats!")


if __name__ == "__main__":
    _test()
