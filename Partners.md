Name: Fucheng Xiao  
Email: <fxiao@haverford.edu>

Contributions: I implemented the core Connect Four game logic and text UI in board.py and main.py, along with the AI (simpleRecursion.py, heuristic.py, minimax.py, and alphabeta.py). I also built benchmark.py to evaluate search speed and node counts across depths, and prepared README.md and GameDemo.txt.

Connections to CS105: recursion, loop, imperative programming, algorithm/computing complexity

---

Name: Ivan Belousov  
Email: <ibelousov@haverford.edu>

Contributions: I created the fetchWinningMove function and it's doctests in simpleRecursion.py. This function basically returns -1 if nothing exists, or else returns the column that wins immediately. I added pre and post conditions in board.py for make_move and also doctest that checks if undo restores the whole board. Also, invalid column input caused the program to crash, so I fixed that and made sure it took in the next allowed move. Moreover, strip whitespace when people input stuff so it doesn't get rejected.

Connections to CS105: functions, loops, conditionals, preconditions, postconditions, doctests

---

Name: Jhair Ventocilla  
Email: <jventocill@haverford.edu>

Contributions: I simplified two functions in board.py without changing their behavior. I rewrote copy_state to copy the board in one line instead of a nested loop, and get_legal_moves as a list comprehension instead of a loop (commit 55d5464).

Connections to CS105: lists, aliasing, code refactoring
