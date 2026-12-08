from typing import Literal

import cv2
from cv2.typing import MatLike


def scanner(
    img: MatLike,
    scan_type: Literal["q", "b"],
) -> tuple[list[str], MatLike] | None:
    """Scans the image looking for QR codes or barcodes.

    Args:
        img: Source image in OpenCV format.
        scan_type: Type of code to detect ('q' - QR Code, 'b' - barcode)

    Returns:
        Tuple with list of all data that is read and MatLike with corners of code. If no code is found it returns None.
    """
    if scan_type not in ["q", "b"]:
        return
    if scan_type == "q":
        detector = cv2.QRCodeDetector()
    if scan_type == "b":
        detector = cv2.barcode.BarcodeDetector()
    ret, data, points, _ = detector.detectAndDecodeMulti(img)
    if not ret:
        return
    return list(data), points


def draw(
    img: MatLike,
    points: MatLike,
    draw_text: bool = False,
    data: list[str] | None = None,
    color: tuple[int, int, int] = (0, 0, 200),
    size: int = 3,
) -> None:
    """Draws bounding boxes and optional decoded text around detected codes in-place.

    Args:
        img: Source image in OpenCV format.
        points: MatLike from scanner().
        draw_text: Bool checking if we want to draw text with data found. Default False.
        data: Raw data from scanner(). Needed with draw_text.
        color: Color of the box in BGR format. Default (0, 0, 200).
        size: Width of the box. Default 3.
    """
    cv2.polylines(img, points.astype(int), True, color, size)
    if draw_text and data:
        for s, p in zip(data, points):
            _ = cv2.putText(
                img,
                s,
                p[0].astype(int),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                color,
                2,
                cv2.LINE_AA,
            )
