#!/usr/bin/env python3
import cv2
import numpy as np

if __name__ == "__main__":
    print(cv2.__version__)
    print(np.__version__)

from camera import Camera

with Camera(0) as cam:
    while True:
        frame = cam.get_frame()

        if frame is None:
            continue

        cv2.imshow("Okno", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cv2.destroyAllWindows()
