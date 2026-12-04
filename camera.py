import cv2

class Camera:
    def __init__(self, source=0) -> None:
        self.source = source
        self._cap = None

    def __enter__(self):
        self._cap = cv2.VideoCapture(self.source)
        if not self._cap.isOpened():
            raise RuntimeError(f"Failed to open camera source {self.source}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._cap.release()
        return False

    def getFrame(self):
        ret, frame = self._cap.read()
        if not ret:
            raise RuntimeError("Failed to acquire frame")
        return frame

