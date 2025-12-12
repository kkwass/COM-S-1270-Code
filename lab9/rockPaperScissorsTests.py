# Karlee Wasson   11-19-25
# Lab 9 
# Rock paper scissors in python (tests)


import pytest
import rockPaperScissors as rps

# Tests for generateComputerMove()

def test_generate_computer_move_returns_valid_string():
    # should only ever return Rock, Paper, or Scissors.
    valid_moves = {"Rock", "Paper", "Scissors"}
    # call several times just to be safe
    for _ in range(50):
        move = rps.generateComputerMove()
        assert move in valid_moves

# Tests for determineWinner()

def test_determine_winner_draw_cases():
    assert rps.determineWinner("Rock", "Rock") == "Draw"
    assert rps.determineWinner("Paper", "Paper") == "Draw"
    assert rps.determineWinner("Scissors", "Scissors") == "Draw"

def test_determine_winner_rock_vs_paper():
    assert rps.determineWinner("Rock", "Paper") == "Paper"
    assert rps.determineWinner("Paper", "Rock") == "Paper"

def test_determine_winner_rock_vs_scissors():
    assert rps.determineWinner("Rock", "Scissors") == "Rock"
    assert rps.determineWinner("Scissors", "Rock") == "Rock"

def test_determine_winner_paper_vs_scissors():
    assert rps.determineWinner("Paper", "Scissors") == "Scissors"
    assert rps.determineWinner("Scissors", "Paper") == "Scissors"

# Tests for playRound()

def test_play_round_human_wins(monkeypatch):
    def fake_computer_move():
        return "Rock"  
    monkeypatch.setattr(rps, "generateComputerMove", fake_computer_move)

    result = rps.playRound("Paper") 
    assert result == "Human Wins!"

def test_play_round_computer_wins(monkeypatch):
    def fake_computer_move():
        return "Scissors"  
    monkeypatch.setattr(rps, "generateComputerMove", fake_computer_move)

    result = rps.playRound("Paper")  
    assert result == "Computer Wins!"

def test_play_round_draw(monkeypatch):
    """playRound() should report a draw when moves are the same."""
    def fake_computer_move():
        return "Rock"
    monkeypatch.setattr(rps, "generateComputerMove", fake_computer_move)

    result = rps.playRound("Rock")
    assert result == "Draw!"