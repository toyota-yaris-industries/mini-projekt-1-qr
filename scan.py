import cv2
from cv2.typing import MatLike


def qr_scanner(img: MatLike, draw_text: bool) -> list[str] | None:
    detector = cv2.QRCodeDetector()
    ret, data, points, _ = detector.detectAndDecodeMulti(img)
    if ret == False:
        return
    img = cv2.polylines(img, points.astype(int), True, (0, 255, 0), 3)
    if draw_text:
        for s, p in zip(data, points):
            img = cv2.putText(
                img,
                s,
                p[0].astype(int),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2,
                cv2.LINE_AA,
            )
    return list(data)
