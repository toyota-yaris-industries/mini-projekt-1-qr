import cv2
from cv2.typing import MatLike

class Camera:
    def __init__(self, source: int | str | None =0) -> None:
        self.source = source
        self._cap = None

    def __enter__(self):
        if self.source is None:
            raise RuntimeError(f"Failed to open camera source {self.source}")
        self._cap = cv2.VideoCapture(self.source)
        if not self._cap.isOpened():
            raise RuntimeError(f"Failed to open camera source {self.source}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._cap == None:
            return False
        self._cap.release()
        return False

    def get_frame(self) -> MatLike | None:
        """Tries to capture a frame from active OpenCV video capture.
        Returns:
            Returns current frame image data or None if the capture didn't succeed.
        """
        if self._cap == None:
            raise RuntimeError("Tried to read frame from uninitialized camera");
        ret, frame = self._cap.read()
        if not ret:
            raise RuntimeError("Failed to acquire frame")
        return frame

