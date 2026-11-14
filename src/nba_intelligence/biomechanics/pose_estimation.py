"""Optional image-only MediaPipe 2D pose overlays; not calibrated 3D biomechanics."""
from __future__ import annotations
from .angles import angle_2d

JOINTS = {
    "Left Elbow": ("LEFT_SHOULDER", "LEFT_ELBOW", "LEFT_WRIST"),
    "Right Elbow": ("RIGHT_SHOULDER", "RIGHT_ELBOW", "RIGHT_WRIST"),
    "Left Knee": ("LEFT_HIP", "LEFT_KNEE", "LEFT_ANKLE"),
    "Right Knee": ("RIGHT_HIP", "RIGHT_KNEE", "RIGHT_ANKLE"),
    "Left Hip": ("LEFT_SHOULDER", "LEFT_HIP", "LEFT_KNEE"),
    "Right Hip": ("RIGHT_SHOULDER", "RIGHT_HIP", "RIGHT_KNEE"),
}


def analyze_pose_frame(frame_rgb, min_visibility: float = .55):
    """Return annotated RGB frame, visible 2D joint angles, and status."""
    try:
        import mediapipe as mp
        import cv2
    except ImportError as exc:
        raise RuntimeError("MediaPipe pose extra is not installed. Run: pip install -e '.[pose]'") from exc
    if not hasattr(mp, "solutions"):
        raise RuntimeError("This MediaPipe build does not expose the supported solutions.pose API.")
    pose_api = mp.solutions.pose
    with pose_api.Pose(static_image_mode=True, model_complexity=1,
                       min_detection_confidence=.55) as pose:
        result = pose.process(frame_rgb)
    if not result.pose_landmarks:
        return frame_rgb, {}, "No person detected in this frame. Try a clearer full-body view."
    image = frame_rgb.copy()
    h,w = image.shape[:2]
    lm = result.pose_landmarks.landmark
    by_name = {item.name: lm[item.value] for item in pose_api.PoseLandmark}
    angles = {}
    for title, (a,b,c) in JOINTS.items():
        coords = [by_name[k] for k in (a,b,c)]
        if min(k.visibility for k in coords) < min_visibility:
            continue
        try:
            angle = angle_2d((coords[0].x, coords[0].y),
                             (coords[1].x, coords[1].y),
                             (coords[2].x, coords[2].y))
        except ValueError:
            continue
        angles[title] = round(angle,1)
        j = coords[1]
        cv2.putText(image, f"{angle:.0f} deg", (int(j.x*w)+8,int(j.y*h)-7),
                    cv2.FONT_HERSHEY_SIMPLEX, .45, (255,219,56), 2)
    for start,end in pose_api.POSE_CONNECTIONS:
        a,b = lm[start],lm[end]
        if min(a.visibility,b.visibility) < min_visibility:
            continue
        cv2.line(image,(int(a.x*w),int(a.y*h)),(int(b.x*w),int(b.y*h)),(42,230,160),2)
    for p in lm:
        if p.visibility >= min_visibility:
            cv2.circle(image,(int(p.x*w),int(p.y*h)),3,(249,130,42),-1)
    return image, angles, "2D image-plane measurements only; not calibrated 3D joint mechanics."
