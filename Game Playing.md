 **Introduction to Computer Science         CS105**  
   
Lab9/Project: Game Playing

**Game Playing**

* Design and implement an application to maintain a "game state" for a game, i.e., the total position of the board, for a game such as checkers, connect-four, or tic-tac-toe (if you wish to suggest another game, that is fine, as long as you get approval before Thanksgiving break). Include functions to perform updates to this "game state", i.e., make a move, and a test suite for these functions.

* Include function(s) that can determine whether or not a move is legal, and whether or not someone has won, without updating the game state.

* Include a user interface (text-based is fine) that accepts input about what move a player wishes to make (text is fine), calls the board-update functions only on valid moves, and outputs the new game state, and prints a message when a game has been decided (and who won/lost).

* Demonstrate that your application works, by running the user interface and copy-pasting the text from the terminal window into a file GameDemo.txt.

* **If** working as a team, or doing a solo project for a very simple game such as tic-tac-toe, develop code to play a game as one of the persons \--- please keep the algorithm simple, look ahead with a reasonable strategy to evaluate board strength.  
  * One basic idea is usually to call a function for each of the computer's possible moves, and then pick the one that gives the computer the best score … that function should call something to consider all the *person's* next moves, and pick the one that seems to be best for the person (i.e., guess what the opponent would do), and that function should use the original to consider the computer's best move: recursion\!  
  * But, this approach will be so much recursion that it will run unreasonably slowly for any game more interesting than tic-tac-toe. So, you'll need some "heuristic" to decide after, say, three or four levels of recursion, how "good" this outcome is for each person (e.g., count the number of checkers each has, etc.)

* You do **not** have to have a graphical user interface. If you wish to explore this possibility, talk to your professor in advance, and get approval in writing/email.

**Discussion/Presentation questions**:

* Are there multiple possible ways to record the "game state"? If so, what are the advantages and disadvantages of each (if you can just think of several, a solo project presentation could speculate; a team project could explore a variety of different representations, possibly each in its own files/module but having functions of the same name, so that the user interface could import either one and still work.

* For a team project, you should normally have some way to come up with the computer's move that's better than just "make any legal move": discuss how you pick a good move. The classic algorithm is "min/max search", though you do not have to implement that specifically. If you do, and you're working on a non-trivial game (i.e., something other than tic-tac-toe), are there multiple heuristics you could use to evaluate how "good" a partially-played game is for one player? If so, is it ever worth exploring a more complicated heuristic and reducing the number of levels of recursion? (A team could implement multiple choices and then try them, or even play them against each other.)

