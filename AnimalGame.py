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

        pass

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
        pass

    def get_game_state(self):
        """
        Purpose
        - Returns game_state(e.g. 'UNFINISHED', 'TANGERINE_WON', 'AMETHYST_WON')
        """
        pass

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
        pass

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
        pass

    def is_possible_move(self, move_from, move_to):
        """
        Purpose
        - Decides whether the move is valid or not.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        """
        pass

    def path_check(self, move_from, move_to, board):
        """
        Purpose
        - Checks if there is any piece blocking the path.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """
        pass

    def get_color(self):
        """
        Purpose
        - Returns an object's color attribute.
        """


class Marmoset(Piece):
    """
    Responsibility
    - Determines if the move is valid.
    - Checks if there is no pieces blocking the path using path_check method.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to):
        """
        Purpose
        - Decides whether the move is valid or not.
        - Checks if there is any piece blocking the path using path_check method.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        """
        pass

class Wallaby(Piece):
    """
    Responsibility
    - Determines if the move is valid.
    - Checks if there is no pieces blocking the path using path_check method.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to):
        """
        Purpose
        - Decides whether the move is valid or not.
        - Checks if there is any piece blocking the path using path_check method.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        """
        pass

class Axolotl(Piece):
    """
    Responsibility
    - Determines if the move is valid.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to):
        """
        Purpose
        - Decides whether the move is valid or not.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        """
        pass

class Pika(Piece):
    """
    Responsibility
    - Determines if the move is valid.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to):
        """
        Purpose
        - Decides whether the move is valid or not.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        """
        pass