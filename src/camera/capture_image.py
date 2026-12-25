from lerobot.cameras.opencv import OpenCVCamera, OpenCVCameraConfig
from PIL import Image

if __package__:
    from .constants import CAMERA_PORT
else:
    from constants import CAMERA_PORT


def capture_image():
    """Capture one RGB image and release the webcam."""
    config = OpenCVCameraConfig(index_or_path=CAMERA_PORT, width=1920, height=1080, fps=15)
    camera = OpenCVCamera(config)
    try:
        camera.connect()
        return Image.fromarray(camera.read())
    finally:
        if camera.is_connected:
            camera.disconnect()


def main():
    """Display a single snapshot until the window closes or Escape is pressed."""
    import tkinter as tk
    from PIL import ImageTk

    image = capture_image()
    window = tk.Tk()
    window.title(f"{CAMERA_PORT} — {image.width} × {image.height}")
    image.thumbnail((window.winfo_screenwidth() - 100, window.winfo_screenheight() - 150))
    photo = ImageTk.PhotoImage(image)
    tk.Label(window, image=photo).pack()
    window.bind("<Escape>", lambda event: window.destroy())
    window.mainloop()


if __name__ == "__main__":
    main()
