from go_engine.board import Board


def test_snapshot_coordinates():
    """Check image orientation, independent rows and unknown observations."""
    board = Board()
    board.grid[0][0] = "B"
    board.grid[8][8] = "?"
    text = str(board)
    assert "A B C D E F G H J" in text
    assert " 9 B . . . . . . . .  9" in text
    assert " 1 . . . . . . . . ?  1" in text
    assert "To play: unknown" in text
    assert "History: unavailable" in text


def test_recorded_game():
    """Distinguish an empty record from numbered moves, including a pass."""
    history = []
    board = Board(size=19, to_play="B", history=history)
    assert "History: no moves yet" in str(board)
    history.extend([("B", "T19"), ("W", "pass")])
    board.grid[0][18] = "B"
    text = str(board)
    assert "19×19" in text and "To play: Black" in text
    assert "Q R S T" in text
    assert "1. B T19\n  2. W pass" in text
