if __package__:
    from .pumpControl import detectArduino
else:
    from pumpControl import detectArduino


if __name__ == "__main__":
    print(detectArduino())
