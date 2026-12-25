from pathlib import Path

import cv2
import pytest


def detect_board(image, corners, size):
    """Stand in for the detector until it can run without a webcam or window."""
    raise NotImplementedError("TODO: extract detect_board from the camera script")


@pytest.mark.xfail(strict=True, raises=NotImplementedError, reason="TODO: import the detector")
def test_detect_board_from_saved_frame():
    """Check all 49 intersections against the six stones in the webcam frame."""
    path = Path(__file__).parent / "data" / "board_7x7.png"
    image = cv2.imread(str(path))
    assert image is not None, f"Could not load {path}"

    # TODO: reselect the grid corners for the cropped image.
    corners = [(652, 580), (1031, 580), (1067, 877), (577, 882)]
    expected = [
        ".......",
        ".......",
        ".WB....",
        ".......",
        "..B.W..",
        "...WB..",
        ".......",
    ]

    board = detect_board(image, corners, size=7)
    assert ["".join(row) for row in board.grid] == expected
