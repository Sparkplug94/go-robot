import cv2
import numpy as np
from lerobot.cameras.configs import ColorMode
from lerobot.cameras.opencv import OpenCVCamera, OpenCVCameraConfig

if __package__:
    from .constants import CAMERA_INDEX
else:
    from constants import CAMERA_INDEX


def capture_image() -> np.ndarray:
    """Capture one 1080p BGR frame for OpenCV and release the webcam."""
    config = OpenCVCameraConfig(
        index_or_path=CAMERA_INDEX, width=1920, height=1080, fps=5, color_mode=ColorMode.BGR
    )
    camera = OpenCVCamera(config)
    try:
        camera.connect()
        return camera.read()
    finally:
        if camera.is_connected:
            camera.disconnect()


def main():
    """Preview a half-size snapshot until the window closes or a key is pressed."""
    image = capture_image()
    cv2.imshow("Camera", cv2.resize(image, (960, 540)))
    while cv2.getWindowProperty("Camera", cv2.WND_PROP_VISIBLE) > 0:
        if cv2.waitKey(50) >= 0:
            break
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
