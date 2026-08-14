# Author: Hoon Lee
# GitHub username: Hoon-1212
# Date: 08/12/2026(KST)
# Description: Unit test program for AnimalGame file.

import unittest
from AnimalGame import AnimalGame, Node, Piece, Marmoset, Wallaby, Axolotl, Pika


class SlidingPieceDistance(unittest.TestCase):
    """
    Tests if Sliding pieces move only valid distances.
    """

    def test_valid_distance_1(self):
        """
        Checks if Marmoset piece could move 1 square.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['a1'], Marmoset)  # Should return True
        move_result = game.make_move('a1', 'b2')
        self.assertTrue(move_result)  # 1 distance case.

    def test_valid_distance_2(self):
        """
        Checks if Marmoset piece could move 2 squares.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['a1'], Marmoset)  # Should return True
        move_result = game.make_move('a1', 'c3')
        self.assertTrue(move_result)  # 2 distance case.

    def test_valid_distance_3(self):
        """
        Checks if Marmoset piece could move 3 squares.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['a1'], Marmoset)  # Should return True
        move_result = game.make_move('a1', 'd4')
        self.assertTrue(move_result)  # 3 distance case.

    def test_valid_distance_4(self):
        """
        Checks if Marmoset piece could move 4 squares.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['a1'], Marmoset)  # Should return True
        move_result = game.make_move('a1', 'e5')
        self.assertFalse(move_result)  # 4 distance case.

    def test_valid_distance_5(self):
        """
        Checks if Wallaby piece could move 1 square.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['b1'], Wallaby)  # Should return True
        move_result = game.make_move('b1', 'b2')
        self.assertTrue(move_result)  # 1 distance case.

    def test_valid_distance_6(self):
        """
        Checks if Wallaby piece could move 2 squares.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['b1'], Wallaby)  # Should return True
        move_result = game.make_move('b1', 'b3')
        self.assertFalse(move_result)  # 2 distance case.


class JumpingPieceDistance(unittest.TestCase):
    """
    Tests if Jumping pieces move only valid distances.
    """

    def test_valid_distance_1(self):
        """
        Checks if Axolotl piece could move 4 squares.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['c1'], Axolotl)  # Should return True
        move_result = game.make_move('c1', 'g5')
        self.assertTrue(move_result)  # 4 distance case.

    def test_valid_distance_2(self):
        """
        Checks if Axolotl piece could move 3 squares.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['c1'], Axolotl)  # Should return True
        move_result = game.make_move('c1', 'f4')
        self.assertFalse(move_result)  # 3 distance case.

    def test_valid_distance_3(self):
        """
        Checks if Axolotl piece could move 5 squares.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['c1'], Axolotl)  # Should return True
        game._board['b2'] = game._board['b1']
        game._board['b1'] = game._board['c1']
        game._board['c1'] = None  # Moves b1 wallaby 1 square forward, and c1 axolotl to b1.
        move_result = game.make_move('b1', 'g6')
        self.assertFalse(move_result)  # 5 distance case.

    def test_valid_distance_4(self):
        """
        Checks if Pika piece could move 2 squares.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['d1'], Pika)  # Should return True
        move_result = game.make_move('d1', 'd3')
        self.assertTrue(move_result)  # 2 distance case.

    def test_valid_distance_5(self):
        """
        Checks if Pika piece could move 1 square.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['d1'], Pika)  # Should return True
        move_result = game.make_move('d1', 'd2')
        self.assertFalse(move_result)  # 1 distance case.

    def test_valid_distance_6(self):
        """
        Checks if Pika piece could move 3 squares.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['d1'], Pika)  # Should return True
        move_result = game.make_move('d1', 'd4')
        self.assertFalse(move_result)  # 3 distance case.


class DiagonalPieceDirection(unittest.TestCase):
    """
    Tests if Diagonal pieces move only valid directions.
    """

    def test_valid_direction_1(self):
        """
        Tests if Marmoset's alternative 1 square move is valid.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['a1'], Marmoset)  # Should return True
        move_result = game.make_move('a1', 'a2')
        self.assertTrue(move_result)  # Alternative move case(orthogonal)

    def test_valid_direction_2(self):
        """
        Tests if Marmoset's alternative 2 square move is valid.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['a1'], Marmoset)  # Should return True
        move_result = game.make_move('a1', 'a3')
        self.assertFalse(move_result)  # Alternative move case(orthogonal)

    def test_valid_direction_3(self):
        """
        Tests if Marmoset's alternative odd direction move is valid.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['a1'], Marmoset)  # Should return True
        move_result = game.make_move('a1', 'b3')  # advances 2 squares forward and move to its right square.
        self.assertFalse(move_result)  # Alternative move case

    def test_valid_direction_4(self):
        """
        Tests if Axolotl's alternative 1 square move is valid.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['c1'], Axolotl)  # Should return True
        move_result = game.make_move('c1', 'c2')
        self.assertTrue(move_result)  # Alternative move case(orthogonal)

    def test_valid_direction_5(self):
        """
        Tests if Axolotl's alternative 2 square move is valid.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['c1'], Axolotl)  # Should return True
        move_result = game.make_move('c1', 'c3')
        self.assertFalse(move_result)  # Alternative move case(orthogonal)

    def test_valid_direction_6(self):
        """
        Tests if Axolotl's alternative odd direction move is valid.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['c1'], Axolotl)  # Should return True
        move_result = game.make_move('c1', 'd3')  # advances 2 squares forward and move to its right square.
        self.assertFalse(move_result)  # Alternative move case


class OrthogonalPieceDirection(unittest.TestCase):
    """
    Tests if Orthogonal pieces move only valid directions.
    """

    def test_valid_direction_1(self):
        """
        Tests if Wallaby's alternative 1 square move is valid.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['b1'], Wallaby)  # Should return True
        move_result = game.make_move('b1', 'c2')
        self.assertTrue(move_result)  # Alternative move case(diagonal)

    def test_valid_direction_2(self):
        """
        Tests if Wallaby's alternative 2 square move is valid.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['b1'], Wallaby)  # Should return True
        move_result = game.make_move('b1', 'd3')
        self.assertFalse(move_result)  # Alternative move case(diagonal)

    def test_valid_direction_3(self):
        """
        Tests if Wallaby's alternative odd direction move is valid.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['b1'], Wallaby)  # Should return True
        move_result = game.make_move('b1', 'c3')  # advances 2 squares forward and move to its right square.
        self.assertFalse(move_result)  # Alternative move case

    def test_valid_direction_4(self):
        """
        Tests if Pika's alternative 1 square move is valid.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['d1'], Pika)  # Should return True
        move_result = game.make_move('d1', 'e2')
        self.assertTrue(move_result)  # Alternative move case(diagonal)

    def test_valid_direction_5(self):
        """
        Tests if Pika's alternative 2 square move is valid.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['d1'], Pika)  # Should return True
        move_result = game.make_move('d1', 'f3')
        self.assertFalse(move_result)  # Alternative move case(diagonal)

    def test_valid_direction_6(self):
        """
        Tests if Pika's alternative odd direction move is valid.(Edge case)
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['d1'], Pika)  # Should return True
        move_result = game.make_move('d1', 'e3')  # advances 2 squares forward and move to its right square.
        self.assertFalse(move_result)  # Alternative move case


class SlidingBlockingPiece(unittest.TestCase):
    """
    Tests if Sliding pieces are blocked by intervening pieces.
    """

    def test_blocking_piece_1(self):
        """
        Tests if pieces in its path would block Marmoset piece.
        One intervening piece is on +1 square from the starting position.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['a1'], Marmoset)  # Should return True
        test_x = Marmoset('tangerine')
        game._board['b2'] = test_x
        game._coordinate['b2'] = (2,2)
        move_result = game.make_move('a1', 'd4')
        self.assertFalse(move_result)

    def test_blocking_piece_2(self):
        """
        Tests if pieces in its path would block Marmoset piece.
        One intervening piece is on +2 square from the starting position.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['a1'], Marmoset)  # Should return True
        test_x = Marmoset('tangerine')
        game._board['c3'] = test_x
        game._coordinate['c3'] = (3,3)
        move_result = game.make_move('a1', 'd4')
        self.assertFalse(move_result)

    def test_blocking_piece_3(self):
        """
        Tests if pieces in its path would block Marmoset piece.
        Two intervening pieces are on +1 and +2 squares from the starting position.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['a1'], Marmoset)  # Should return True
        test_x = Marmoset('tangerine')
        test_y = Marmoset('tangerine')
        game._board['b2'] = test_x
        game._board['c3'] = test_y
        game._coordinate['b2'] = (2,2)
        game._coordinate['c3'] = (3,3)
        move_result = game.make_move('a1', 'd4')
        self.assertFalse(move_result)


class JumpingBlockingPiece(unittest.TestCase):
    """
    Tests if Jumping pieces are blocked by intervening pieces.
    """

    def test_blocking_piece_1(self):
        """
        Tests if the move is valid for Axolotl piece when there are blocking pieces.
        One intervening piece is on +1 square from the starting position.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['c1'], Axolotl)  # Should return True
        test_x = Axolotl('tangerine')
        game._board['d2'] = test_x
        move_result = game.make_move('c1', 'g5')
        self.assertTrue(move_result)

    def test_blocking_piece_2(self):
        """
        Tests if the move is valid for Axolotl piece when there are blocking pieces.
        One intervening piece is on +3 square from the starting position.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['c1'], Axolotl)  # Should return True
        test_x = Axolotl('tangerine')
        game._board['f4'] = test_x
        move_result = game.make_move('c1', 'g5')
        self.assertTrue(move_result)

    def test_blocking_piece_3(self):
        """
        Tests if the move is valid for Axolotl piece when there are blocking pieces.
        Two intervening pieces are on +1 and +2 squares from the starting position.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['c1'], Axolotl)  # Should return True
        test_x = Axolotl('tangerine')
        test_y = Axolotl('tangerine')
        game._board['d2'] = test_x
        game._board['e3'] = test_y
        move_result = game.make_move('c1', 'g5')
        self.assertTrue(move_result)

    def test_blocking_piece_4(self):
        """
        Tests if the move is valid for Pika piece when there are blocking pieces.
        One intervening piece is on +1 square from the starting position.
        """
        game = AnimalGame()
        self.assertIsInstance(game._board['d1'], Pika)  # Should return True
        test_x = Pika('tangerine')
        game._board['d2'] = test_x
        move_result = game.make_move('d1', 'd3')
        self.assertTrue(move_result)


class CaptureHandling(unittest.TestCase):
    """
    Tests if captures would be handled correctly in valid move with different colored pieces case,
    invalid move with different colored pieces case, and valid move with same colored pieces case.
    """

    def test_capture_1(self):
        """
        Tests if the capture was handled correctly between different colored pieces when the move is valid.
        """
        game = AnimalGame()
        current_turn_node = game._turn
        current_turn = current_turn_node._turn
        test_x = Marmoset('amethyst')
        game._board['d4'] = test_x
        self.assertEqual(current_turn, 'tangerine')
        self.assertEqual(test_x._color, 'amethyst')
        # Each piece on the starting position and the destination are of different colors.
        start_obj = game._board['a1']
        end_obj = game._board['d4']
        move_result = game.make_move('a1', 'd4')
        self.assertTrue(move_result)  # tests validity of the move(valid move)
        self.assertEqual(game._board['d4'], start_obj)  # tests if the target piece was replaced by the chosen piece.
        self.assertNotIn('a1', game._board)  # tests if the position of the chosen piece is empty after the move.
        self.assertNotIn(end_obj, game._board.values())  # tests if the target piece was correctly removed from the board.

    def test_capture_2(self):
        """
        Tests if the capture didn't take place between different colored pieces when the move is not valid.
        """
        game = AnimalGame()
        current_turn_node = game._turn
        current_turn = current_turn_node._turn
        test_x = Marmoset('amethyst')
        game._board['d4'] = test_x
        self.assertEqual(current_turn, 'tangerine')
        self.assertEqual(test_x._color, 'amethyst')
        # Each piece on the starting position and the destination are of different colors.
        start_obj = game._board['a1']
        end_obj = game._board['d4']
        move_result = game.make_move('a1', 'a3')
        self.assertFalse(move_result)  # tests validity of the move(invalid move)
        self.assertEqual(game._board['d4'], end_obj)  # tests if the target piece is not replaced.
        self.assertIs(game._board['a1'], start_obj)  # tests if the chosen piece wasn't moved.

    def test_capture_3(self):
        """
        Tests if the capture didn't take place when the target piece is colored same as the chosen piece.
        """
        game = AnimalGame()
        current_turn_node = game._turn
        current_turn = current_turn_node._turn
        test_x = Marmoset('tangerine')
        game._board['d4'] = test_x
        self.assertEqual(current_turn, 'tangerine')
        self.assertEqual(test_x._color, 'tangerine')
        # the starting piece and the destination piece are of same color.
        start_obj = game._board['a1']
        end_obj = game._board['d4']
        move_result = game.make_move('a1', 'd4')
        self.assertFalse(move_result)  # tests validity of the move(invalid move)
        self.assertEqual(game._board['d4'], end_obj)  # tests if the target piece is not replaced.
        self.assertIs(game._board['a1'], start_obj)  # tests if the chosen piece wasn't moved.


class TurnOrderTest(unittest.TestCase):
    """
    Tests if the turn attribute of AnimalGame class switches correctly every turn.
    Three cases:
    1. Base case(no pieces are moved)
    2. False case(when the move is illegal)
    3. True case(when the move is legal)
    """

    def test_turn_order_handling_1(self):
        """
        Tests the turn handling of AnimalGame class when no pieces are moved.
        """
        game = AnimalGame()
        current_turn_node = game._turn
        current_turn = current_turn_node._turn
        self.assertEqual(current_turn, 'tangerine')  # Base case test

    def test_turn_order_handling_2(self):
        """
        Tests the turn handling of AnimalGame class when the move is illegal.
        """
        game = AnimalGame()
        move_result = game.make_move('a2', 'c4')
        self.assertFalse(move_result)  # Should return False
        current_turn_node = game._turn
        current_turn = current_turn_node._turn
        self.assertEqual(current_turn, 'tangerine')  # False case test

    def test_turn_order_handling_3(self):
        """
        Tests the turn handling of AnimalGame class when the move is legal.
        """
        game = AnimalGame()
        move_result = game.make_move('a1', 'a2')
        self.assertTrue(move_result)  # Should return True
        current_turn_node = game._turn
        current_turn = current_turn_node._turn
        self.assertEqual(current_turn, 'amethyst')  # True case test


class GetGameStateTest(unittest.TestCase):
    """
    Tests if the AnimalGame class returns the game_state attribute correctly through the get_game_state method.
    Three cases:
    1. Base case(no pieces are moved)
    2. False case(when the move is illegal)
    3. True case(when the move is legal)
    """

    def test_get_game_state_1(self):
        """
        Tests the get_game_state method when no pieces are moved.
        """
        game = AnimalGame()
        game_state = game.get_game_state()
        self.assertEqual(game_state, 'UNFINISHED')  # Base case test

    def test_get_game_state_2(self):
        """
        Tests the get_game_state method when the move is illegal.
        """
        game = AnimalGame()
        game_state = game.get_game_state()
        self.assertEqual(game_state, 'UNFINISHED')  # Should return True
        move_result = game.make_move('a1', 'a2')# True
        self.assertTrue(move_result)
        new_game_state = game.get_game_state()
        self.assertEqual(new_game_state, 'UNFINISHED')  # True case test

    def test_get_game_state_3(self):
        """
        Tests the get_game_state method when the move is legal.
        """
        game = AnimalGame()
        game_state = game.get_game_state()
        self.assertEqual(game_state, 'UNFINISHED')  # Should return True
        move_result = game.make_move('a2', 'c4')
        self.assertFalse(move_result)  # Should return False
        new_game_state = game.get_game_state()
        self.assertEqual(new_game_state, 'UNFINISHED')  # False case test


if __name__ == "__main__":
    unittest.main()
