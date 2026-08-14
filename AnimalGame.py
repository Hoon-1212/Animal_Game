# Author: Hoon Lee
# GitHub username: Hoon-1212
# Date: 08/14/2026(KST)
# Description: Writes a modified Chess game named 'Animal game'.
#              Each piece has its individual movement logics.


class AnimalGame:
    """
    Responsibilities
    - Initializes basic settings, such as whether the game is finished or who won the game, the board on which pieces are placed,
    and whose turn it is.
    - Instantiates all the pieces used in a game and nodes from Node class to make a switch for 'turn' using circular linked list approach.

    Communication
    - Node class: To create node objects.
    - Piece class, Piece subclasses: To create piece objects.
    """

    def __init__(self):
        """
        Purpose
        - Initializes game state and 7x7 grid board.
        - Instantiates 2 node objects that refer to 'tangerine' and 'amethyst', respectively.
        - Instantiates all the pieces used in a game(14 pieces in total).
        """

        self._game_state = 'UNFINISHED' # or 'TANGERINE_WON' or 'AMETHYST_WON'

        turn_x = Node('tangerine')
        turn_y = Node('amethyst')
        turn_x.next = turn_y
        turn_y.next = turn_x
        self._turn = turn_x # creates a circular linked list.

        marmoset_t1 = Marmoset('tangerine')
        marmoset_t2 = Marmoset('tangerine')
        wallaby_t1 = Wallaby('tangerine')
        wallaby_t2 = Wallaby('tangerine')
        axolotl_t1 = Axolotl('tangerine')
        axolotl_t2 = Axolotl('tangerine')
        pika_t = Pika('tangerine')

        marmoset_a1 = Marmoset('amethyst')
        marmoset_a2 = Marmoset('amethyst')
        wallaby_a1 = Wallaby('amethyst')
        wallaby_a2 = Wallaby('amethyst')
        axolotl_a1 = Axolotl('amethyst')
        axolotl_a2 = Axolotl('amethyst')
        pika_a = Pika('amethyst')

        self._board = {
            'a1' : marmoset_t1,
            'b1' : wallaby_t1,
            'c1' : axolotl_t1,
            'd1' : pika_t,
            'e1' : axolotl_t2,
            'f1' : wallaby_t2,
            'g1' : marmoset_t2,
            'a7' : marmoset_a1,
            'b7' : wallaby_a1,
            'c7' : axolotl_a1,
            'd7' : pika_a,
            'e7' : axolotl_a2,
            'f7' : wallaby_a2,
            'g7' : marmoset_a2
        }


    def make_move(self, move_from, move_to):
        """
        Purpose
        - Checks edge cases.
        - Moves positions of pieces on the board.
        - Calls piece objects and checks validity of the move using polymorphism.
        - Halts the game when Pika is captured.
        - Switches turns using circular linked list approach.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.

        Return value
        - Edge case checks: returns False when it runs into an edge case.
        - Move validity check: returns True when the move is valid.
        """

        if not isinstance(move_from, str) or not isinstance(move_to, str):
            # checks if the input is not valid(not string).
            return False

        if move_from not in self._board or move_to not in self._board:
            # checks if either of the parameters is not on the board
            return False

        if self._game_state != 'UNFINISHED':
            # checks if the 'game state' is not UNFINISHED, which means the game is finished.
            return False

        if move_from == move_to:
            # checks if the starting position is same as the destination.
            return False

        if self._board[move_from].get_color() != self._turn.get_turn():
            # checks if it is the starting position piece's turn to move.
            return False

        if self._board[move_to].get_color() == self._turn.get_turn():
            # checks if the destination piece's color is same as the moving piece.
            return False

        if not self._board[move_from].is_possible_move(move_from, move_to, self._board):
            # checks if the move is valid.
            return False

        if isinstance(self._board[move_to], Pika):
            self._game_state = f"{self._turn.get_turn().upper()}_WON" # changes the 'game state' to halt the game.
            self._board[move_to] = self._board[move_from] # places the moving piece to the destination.
            del self._board[move_from] # empties the starting position of the moving piece(or the chosen piece).
            print(f"Game Over: {self._turn.get_turn} is the winner") # announces who won the game.
            return

        self._board[move_to] = self._board[move_from] # places the moving piece to the destination.
        del self._board[move_from] # empties the starting position of the moving piece(or the chosen piece).

        self._turn = self._turn.next # changes current turn object's pointer to its next Node object.
        return True

    def get_game_state(self):
        """
        Purpose
        - Returns game_state(e.g. 'UNFINISHED', 'TANGERINE_WON', 'AMETHYST_WON')
        """
        return self._game_state


class Node:
    """
    Responsibility
    - Initializes turn to 'tangerine' or 'amethyst' to decide whose turn the round is.

    Communication
    - AnimalGame class: To create node objects.
    """

    def __init__(self, turn):
        """
        Purpose
        - Initializes turn to label objects with 'tangerine' or 'amethyst'.

        Parameters
        - turn: Takes 'tangerine' or 'amethyst'.
        """
        self._turn = turn

    def get_turn(self):
        """
        Purpose
        - Returns turn to compare it to the color of the piece to be moved.
        """
        return self._turn


class Piece:
    """
    Responsibility
    - Initializes color to identify the objects' side
    - Provides methods to its subclasses.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def __init__(self, color):
        """
        Purpose
        - Initializes color to identify the objects' side

        Parameters
        - color: Takes 'tangerine' or 'amethyst'
        """
        self._color = color

    def is_possible_move(self, move_from, move_to, board):
        """
        Purpose
        - Decides whether the move is valid or not.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """


    def path_check(self, move_from, move_to, board):
        """
        Purpose
        - Checks if there is any piece blocking the path.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """

    def get_color(self):
        """
        Purpose
        - Returns an object's color attribute.
        """
        return self._color


class Marmoset(Piece):
    """
    Responsibility
    - Determines if the move is valid.
    - Checks if there is no pieces blocking the path using path_check method.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to, board):
        """
        Purpose
        - Decides whether the move is valid or not.
        - Checks if there is any piece blocking the path using path_check method.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """


class Wallaby(Piece):
    """
    Responsibility
    - Determines if the move is valid.
    - Checks if there is no pieces blocking the path using path_check method.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to, board):
        """
        Purpose
        - Decides whether the move is valid or not.
        - Checks if there is any piece blocking the path using path_check method.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """


class Axolotl(Piece):
    """
    Responsibility
    - Determines if the move is valid.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to, board):
        """
        Purpose
        - Decides whether the move is valid or not.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """


class Pika(Piece):
    """
    Responsibility
    - Determines if the move is valid.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to, board):
        """
        Purpose
        - Decides whether the move is valid or not.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """