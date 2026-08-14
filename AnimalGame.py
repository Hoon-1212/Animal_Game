# Author: Hoon Lee
# GitHub username: Hoon-1212
# Date: 08/15/2026(KST)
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
        pika_t = Pika('tangerine') # instantiates tangerine pieces.

        marmoset_a1 = Marmoset('amethyst')
        marmoset_a2 = Marmoset('amethyst')
        wallaby_a1 = Wallaby('amethyst')
        wallaby_a2 = Wallaby('amethyst')
        axolotl_a1 = Axolotl('amethyst')
        axolotl_a2 = Axolotl('amethyst')
        pika_a = Pika('amethyst') # instantiates amethyst pieces.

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
        # initializes piece board

        self._coordinate = {
            'a1': (1,1),
            'b1': (2,1),
            'c1': (3,1),
            'd1': (4,1),
            'e1': (5,1),
            'f1': (6,1),
            'g1': (7,1),
            'a7': (1,7),
            'b7': (2,7),
            'c7': (3,7),
            'd7': (4,7),
            'e7': (5,7),
            'f7': (6,7),
            'g7': (7,7)
        }
        # initializes piece coordinates

        self._list_col = ['a', 'b', 'c', 'd', 'e','f', 'g'] # initializes column list
        self._list_row = ['1', '2', '3', '4', '5', '6', '7'] # initializes row list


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

        if move_from not in self._board:
            # checks if the starting position is empty.
            return False

        if len(move_to) != 2 or move_to[0] not in self._list_col or move_to[1] not in self._list_row:
            # checks if the destination is inside the board.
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

        if move_to in self._board and self._board[move_to].get_color() == self._turn.get_turn():
            # checks if the destination piece's color is same as the moving piece.
            return False

        if not self._board[move_from].is_possible_move(move_from, move_to, self._board, self._coordinate):
            # checks if the move is valid.
            return False

        if move_to in self._board and isinstance(self._board[move_to], Pika):
            self._game_state = f"{self._turn.get_turn().upper()}_WON" # changes the 'game state' to halt the game.
            self.set_board(move_from, move_to) # updates piece board
            self.set_coordinate(move_from, move_to) # updates piece coordinate
            print(f"Game Over: {self._turn.get_turn} is the winner") # announces who won the game.
            return

        self.set_board(move_from, move_to) # updates piece board
        self.set_coordinate(move_from, move_to) # updates piece coordinate

        self._turn = self._turn.next # changes current turn object's pointer to its next Node object.
        return True

    def get_game_state(self):
        """
        Purpose
        - Returns game_state(e.g. 'UNFINISHED', 'TANGERINE_WON', 'AMETHYST_WON')
        """

        return self._game_state

    def set_board(self, move_from, move_to):
        """
        Purpose
        - Updates piece board.
        """

        self._board[move_to] = self._board[move_from]  # places the moving piece to the destination.
        del self._board[move_from]  # empties the starting position of the moving piece(or the chosen piece).


    def set_coordinate(self, move_from, move_to):
        """
        Purpose
        - Updates piece coordinates.
        """

        diff_x, diff_y = self._board[move_to].coordinate_difference(move_from, move_to)
        # tuple unpacking from return value of the method 'coordinate_difference'

        if abs(diff_x) == abs(diff_y): # diagonal case
            x, y = self._coordinate[move_from] # tuple unpacking
            new_coordinate = (x + diff_x, y + diff_y) # creates new coordinate
            self._coordinate[move_to] = new_coordinate # creates new key-value pair in the data member
            del self._coordinate[move_from] # empties the starting position coordinate

        if diff_x == 0: # orthogonal case
            x, y = self._coordinate[move_from] # tuple unpacking
            new_coordinate = (x, y + diff_y) # creates new coordinate
            self._coordinate[move_to] = new_coordinate # creates new key-value pair in the data member
            del self._coordinate[move_from] # empties the starting position coordinate

        if diff_y == 0: # orthogonal case
            x, y = self._coordinate[move_from] # tuple unpacking
            new_coordinate = (x + diff_x, y) # creates new coordinate
            self._coordinate[move_to] = new_coordinate # creates new key-value pair in the data member
            del self._coordinate[move_from] # empties the starting position coordinate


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

    def coordinate_difference(self, move_from, move_to):
        """
        Purpose
        - Calculates the difference between two coordinates.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        """

        diff_x = ord(move_to[0]) - ord(move_from[0])
        # difference between x coordinates of the starting position and the destination
        diff_y = int(move_to[1]) - int(move_from[1])
        # difference between y coordinates of the starting position and the destination

        return diff_x, diff_y


    def path_check(self, move_from, move_to, board, coordinate, iteration):
        """
        Purpose
        - Checks if there is any piece blocking the path.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """

        a = ord(move_from[0]) - 96
        b = int(move_from[1])
        c = ord(move_to[0]) - 96
        d = int(move_to[1]) # covers the case when move_to is None

        if a > c and b > d: # to the left, to the bottom
            for sq in range(iteration): # iterates 'iteration' times
                new_coord = (a - (sq + 1), b - (sq + 1)) # traverses through squares in the direction
                if new_coord in coordinate.values(): # finds an obstacle
                    return False
            return True

        if a > c and b < d: # to the left, to the top
            for sq in range(iteration): # iterates 'iteration' times
                new_coord = (a - (sq + 1), b + (sq + 1)) # traverses through squares in the direction
                if new_coord in coordinate.values(): # finds an obstacle
                    return False
            return True

        if a < c and b > d: # to the right, to the bottom
            for sq in range(iteration): # iterates 'iteration' times
                new_coord = (a + (sq + 1), b - (sq + 1)) # traverses through squares in the direction
                if new_coord in coordinate.values(): # finds an obstacle
                    return False
            return True

        if a < c and b < d: # to the right, to the top
            for sq in range(iteration): # iterates 'iteration' times
                new_coord = (a + (sq + 1), b + (sq + 1)) # traverses through squares in the direction
                if new_coord in coordinate.values(): # finds an obstacle
                    return False
            return True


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

    def is_possible_move(self, move_from, move_to, board, coordinate):
        """
        Purpose
        - Decides whether the move is valid or not.
        - Checks if there is any piece blocking the path using path_check method.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """

        diff_x, diff_y = self.coordinate_difference(move_from, move_to)
        diff_x = abs(diff_x)
        diff_y = abs(diff_y)

        if diff_x == diff_y and 1 <= diff_y <= 3: # diagonal move and correct distance(integer from 1 through 3)
            if diff_y == 1:
                return True

            if diff_y == 2: # when moves 2 squares
                return self.path_check(move_from, move_to, board, coordinate, 1) # checks obstacle in its path

            if diff_y == 3: # when moves 3 squares
                return self.path_check(move_from, move_to, board, coordinate, 2) # checks obstacle in its path

        if diff_x == 0 and diff_y == 1: # orthogonal move(alternative), vertical direction, and correct distance
            return True

        if diff_y == 0 and diff_x == 1: # orthogonal move(alternative), horizontal direction, and correct distance
            return True

        return False # invalid move


class Wallaby(Piece):
    """
    Responsibility
    - Determines if the move is valid.
    - Checks if there is no pieces blocking the path using path_check method.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to, board, coordinate):
        """
        Purpose
        - Decides whether the move is valid or not.
        - Checks if there is any piece blocking the path using path_check method.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """

        diff_x, diff_y = self.coordinate_difference(move_from, move_to)
        diff_x = abs(diff_x)
        diff_y = abs(diff_y)

        if diff_x == diff_y and diff_y == 1: # diagonal move(alternative) and correct distance
            return True

        if diff_x == 0 and diff_y == 1: # orthogonal move, vertical direction, and correct distance
            return True

        if diff_y == 0 and diff_x == 1: # orthogonal move, horizontal direction, and correct distance
            return True

        return False # invalid move


class Axolotl(Piece):
    """
    Responsibility
    - Determines if the move is valid.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to, board, coordinate):
        """
        Purpose
        - Decides whether the move is valid or not.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """

        diff_x, diff_y = self.coordinate_difference(move_from, move_to)
        diff_x = abs(diff_x)
        diff_y = abs(diff_y)

        if diff_x == diff_y and diff_y == 4:  # diagonal move and correct distance
            return True

        if diff_x == 0 and diff_y == 1: # orthogonal move(alternative), vertical direction, and correct distance
            return True

        if diff_y == 0 and diff_x == 1: # orthogonal move(alternative), horizontal direction, and correct distance
            return True

        return False # invalid move


class Pika(Piece):
    """
    Responsibility
    - Determines if the move is valid.

    Communication
    - AnimalGame class: To create piece objects.
    """

    def is_possible_move(self, move_from, move_to, board, coordinate):
        """
        Purpose
        - Decides whether the move is valid or not.

        Parameters
        - move_from: The starting position of the piece to be moved.
        - move_to: The position that the piece will be placed.
        - board: Provides references to the positions.
        """

        diff_x, diff_y = self.coordinate_difference(move_from, move_to)
        diff_x = abs(diff_x)
        diff_y = abs(diff_y)

        if diff_x == diff_y and diff_y == 1: # diagonal move(alternative) and correct distance
            return True

        if diff_x == 0 and diff_y == 2: # orthogonal move, vertical direction, and correct distance
            return True

        if diff_y == 0 and diff_x == 2: # orthogonal move, horizontal direction, and correct distance
            return True

        return False # invalid move