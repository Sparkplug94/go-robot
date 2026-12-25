from src.camera.capture_image import capture_image
from src.go_engine.board import Board
import cv2
import numpy as np

img = capture_image()
preview = img.copy()
corners = []
skip = True
stored_corners = [(652, 580), (1031, 580), (1067, 877), (577, 882)]
board_size = 7

def select_corner(event, x, y, flags, param):
    """Record a clicked corner and draw a green dot."""
    if event == cv2.EVENT_LBUTTONDOWN and len(corners) < 4:
        corners.append((x, y))
        print(corners)
        cv2.circle(preview, (x, y), 5, (0, 255, 0), -1)

# select corners (or use stored corners above)
if not skip:
    cv2.namedWindow("Board") # board is the identifier of the window
    cv2.setMouseCallback("Board", select_corner) # on mouse click, run select_corner with specific event

    while True:
        cv2.imshow("Board", preview)
        key = cv2.waitKey(20) # wait 20 ms

        if key == 13:  # Enter
            if len(corners) == 4:
                break
            print("Select four corners first")

        elif key == ord("r"):
            corners.clear()
            preview = img.copy()

    cv2.destroyAllWindows()
else:
    corners = stored_corners
print(f'corners: {corners}')

# check number of corners
if len(corners) != 4:
    raise ValueError("Select exactly four corners")

# Split by height, then order each pair from left to right.
corners = sorted(corners, key=lambda p: p[1])
top = sorted(corners[:2], key=lambda p: p[0])
bottom = sorted(corners[2:], key=lambda p: p[0])

# Both arrays use top left, top right, bottom left, bottom right.
src = np.float32(top + bottom)
dst = np.float32([
    [50, 50],
    [850, 50],
    [50, 850],
    [850, 850],
])
M = cv2.getPerspectiveTransform(src, dst)

### 3. Apply the transformation

rectified = cv2.warpPerspective(img, M, (900, 900))

### 4. detect white and black stone positions by measuring brightness at all the intersections.

gray = cv2.cvtColor(rectified, cv2.COLOR_BGR2GRAY)

board = Board(size=board_size)
# Include both outer grid lines, regardless of the number of intersections.
positions = np.linspace(50, 850, board.size).round().astype(int)
# Sample a square half as wide as the distance between intersections.
spacing = positions[1] - positions[0]
radius = round(spacing / 4)
for row, y in enumerate(positions):
    for col, x in enumerate(positions):
        patch = gray[y-radius:y+radius, x-radius:x+radius]
        brightness = np.mean(patch)

        if not np.isfinite(brightness):
            board.grid[row][col] = "?"
        elif brightness < 60:
            board.grid[row][col] = "B"
        elif brightness > 200:
            board.grid[row][col] = "W"

print(board)
cv2.imshow("Rectified Board", rectified)
cv2.waitKey(0)
cv2.destroyAllWindows()
