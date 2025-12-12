# Karlee Wasson   11-19-25
# Lab 9 
# Connect four in python (tests)


import pytest
import fourInSequence as fs

def make_board(rows=6, cols=7):
    empty = fs.getPlayerPiece(0)
    return [[empty for _ in range(cols)] for _ in range(rows)]

# checkWinner() Tests

def test_check_winner_empty_board():
    # empty board should NOT be a winner
    board = make_board()
    assert fs.checkWinner(board, 1) is False
    assert fs.checkWinner(board, 2) is False


def test_check_winner_horizontal():
    board = make_board()
    p1 = fs.getPlayerPiece(1)

    r = 5
    board[r][0] = p1
    board[r][1] = p1
    board[r][2] = p1
    board[r][3] = p1

    assert fs.checkWinner(board, 1) is True


def test_check_winner_vertical():
    board = make_board()
    p2 = fs.getPlayerPiece(2)

    c = 3
    board[5][c] = p2
    board[4][c] = p2
    board[3][c] = p2
    board[2][c] = p2

    assert fs.checkWinner(board, 2) is True


def test_check_winner_positive_diagonal():
    # Bottom-left to top-right 
    board = make_board()
    p1 = fs.getPlayerPiece(1)

    board[5][0] = p1
    board[4][1] = p1
    board[3][2] = p1
    board[2][3] = p1

    assert fs.checkWinner(board, 1) is True


def test_check_winner_negative_diagonal():
    board = make_board()
    p2 = fs.getPlayerPiece(2)

    board[2][0] = p2
    board[3][1] = p2
    board[4][2] = p2
    board[5][3] = p2

    assert fs.checkWinner(board, 2) is True


def test_check_draw_false_if_empty_exists():
    board = make_board()
    assert fs.checkDraw(board) is False


def test_check_draw_full_board():
    board = make_board()
    p1 = fs.getPlayerPiece(1)
    p2 = fs.getPlayerPiece(2)

    for r in range(6):
        for c in range(7):
            board[r][c] = p1 if (r + c) % 2 == 0 else p2

    assert fs.checkDraw(board) is True

def test_next_move_win_horizontal():
    board = make_board()
    p1 = fs.getPlayerPiece(1)

    # bottom row 0–2 filled, 3 open - should win
    for c in range(3):
        board[5][c] = p1

    assert fs.checkForNextMoveWin(board, 1) == 3


def test_next_move_win_vertical():
    board = make_board()
    p2 = fs.getPlayerPiece(2)

    col = 4
    board[5][col] = p2
    board[4][col] = p2
    board[3][col] = p2

    assert fs.checkForNextMoveWin(board, 2) == col


def test_next_move_win_none():
    board = make_board()
    assert fs.checkForNextMoveWin(board, 1) == -1

def test_check_adjacent_empty_board_returns_minus_one():
    board = make_board()
    assert fs.checkAdjacent(board, 1) == -1


def test_check_adjacent_prefers_column_with_two_neighbors():
    board = make_board()
    p1 = fs.getPlayerPiece(1)

    board[5][2] = p1
    board[5][4] = p1

    result = fs.checkAdjacent(board, 1)
    assert result in (2, 3, 4)