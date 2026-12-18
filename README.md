## Usage

Run the interactive game:

```bash
python3 main.py
```

## Benchmark Results

Measured on **Apple M5 Pro (24 GB)** running **Python 3.14.10** via `python3 benchmark.py`:

```text
Endgame check (4 empty cells):
simpleRecursion  col=3  time=0.19ms
minimax(d=4)     col=3  score=100003  nodes=44  time=0.15ms
alphabeta(d=4)   col=3  score=100003  nodes=20  time=0.08ms

Midgame board:
0 1 2 3 4 5 6
. . . . . . .
. . . . . . .
. . . . . . .
. . . O . . .
. . X X . . .
. . O X O . .

Depth 2:
  minimax           col=4  score=116  nodes=57  time=0.85ms
  alphabeta         col=4  score=116  nodes=41  time=0.57ms  speedup=1.5x  same_move=True
  alphabeta+order   col=4  score=116  nodes=33  time=0.44ms  speedup=1.9x  same_score=True
Depth 3:
  minimax           col=4  score=150  nodes=400  time=5.54ms
  alphabeta         col=4  score=150  nodes=204  time=2.74ms  speedup=2.0x  same_move=True
  alphabeta+order   col=4  score=150  nodes=128  time=1.54ms  speedup=3.6x  same_score=True
Depth 4:
  minimax           col=4  score=86  nodes=2786  time=38.87ms
  alphabeta         col=4  score=86  nodes=933  time=11.88ms  speedup=3.3x  same_move=True
  alphabeta+order   col=4  score=86  nodes=423  time=5.1ms  speedup=7.6x  same_score=True
Depth 5:
  minimax           col=4  score=126  nodes=19463  time=262.09ms
  alphabeta         col=4  score=126  nodes=3625  time=44.99ms  speedup=5.8x  same_move=True
  alphabeta+order   col=4  score=126  nodes=1644  time=20.1ms  speedup=13.0x  same_score=True
Depth 6:
  minimax           col=4  score=56  nodes=131737  time=1848.93ms
  alphabeta         col=4  score=56  nodes=12909  time=161.49ms  speedup=11.4x  same_move=True
  alphabeta+order   col=4  score=56  nodes=4799  time=53.75ms  speedup=34.4x  same_score=True
```

## Acknowledgments

Thanks to 
https://github.com/KeithGalli/Connect4-Python

https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning
