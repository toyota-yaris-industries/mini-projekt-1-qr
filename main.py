#!/usr/bin/env python3
import cv2
from cv2.typing import MatLike
import numpy as np

if __name__ == "__main__":
    print(cv2.__version__)
    print(np.__version__)

from camera import Camera
from scan import scanner, draw
frameNumber = 0

scannedDataBarcode = None
scannedPointsBarcode = None

scannedDataQR = None
scannedPointsQR = None

def preprocessImage(frame) -> MatLike:
    frame_gs = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(frame_gs, (0, 0), 10.0)
    frame_modified = cv2.addWeighted(frame_gs, 5.0, blur, -4.0, 0)

    return frame_modified


with Camera(0) as cam:
    while True:

        frame = cam.get_frame()

        if frame is None:
            continue

        frame_modified = preprocessImage(frame)
        if frameNumber % 1 == 0:
            scannedData = scanner(frame_modified,'b')
            if scannedData:
                scannedDataBarcode, scannedPointsBarcode = scannedData
            else:
                scannedDataBarcode = None
                scannedPointsBarcode = None
            scannedData = scanner(frame_modified, 'q')
            if scannedData:
                scannedDataQR, scannedPointsQR = scannedData
            else:
                scannedDataQR = None
                scannedPointsQR = None

        if scannedPointsBarcode is not None:
            draw(frame,scannedPointsBarcode, True, scannedDataBarcode)
        if scannedPointsQR is not None:
            draw(frame, scannedPointsQR, True, scannedDataQR)

        cv2.imshow("Okno", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        frameNumber += 1

cv2.destroyAllWindows()
