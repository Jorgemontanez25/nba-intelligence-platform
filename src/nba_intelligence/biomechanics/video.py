"""Local video frame extraction. Never sends a video to third-party services."""
from pathlib import Path
import cv2


def inspect_video(path: Path) -> dict:
    cap = cv2.VideoCapture(str(path))
    try:
        if not cap.isOpened():
            raise ValueError("Video cannot be opened; check file/codec")
        count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = float(cap.get(cv2.CAP_PROP_FPS))
        return {"frame_count": count, "fps_reported": fps, "width": int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), "height": int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}
    finally:
        cap.release()


def get_frame_rgb(path: Path, frame_index: int):
    cap = cv2.VideoCapture(str(path))
    try:
        if not cap.isOpened():
            raise ValueError("Unable to open video")
        if frame_index < 0:
            raise ValueError("frame_index must be >= 0")
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(frame_index))
        ok, frame = cap.read()
        if not ok:
            raise IndexError("Frame is not decodable or is outside the video")
        timestamp_ms = float(cap.get(cv2.CAP_PROP_POS_MSEC))
        return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), timestamp_ms
    finally:
        cap.release()
