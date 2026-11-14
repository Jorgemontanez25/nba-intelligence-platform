"""Biomechanics preview UI. Analysis only runs on locally uploaded videos."""
import hashlib
import os
import tempfile
from pathlib import Path
import streamlit as st
from nba_intelligence.biomechanics.video import inspect_video, get_frame_rgb
from nba_intelligence.biomechanics.video_sources import parse_video_source
from nba_intelligence.biomechanics.pose_estimation import analyze_pose_frame

st.title("Biomechanics & Player Development")
st.caption("Video review · Exact frame navigation · Optional 2D pose estimation")
st.warning("Only use videos you have permission to analyze. Uploaded files are stored temporarily on the app host. Do not expose this tool publicly without authentication, file limits and retention controls.")

uploaded, url_tab = st.tabs(["Upload Video", "Video Link Preview"])
with url_tab:
    st.subheader("YouTube or Direct Video Link")
    raw_url = st.text_input("Paste a YouTube or HTTPS video link", placeholder="https://www.youtube.com/watch?v=...")
    if raw_url:
        try:
            source = parse_video_source(raw_url)
            st.video(source.preview_url)
            st.info("Preview only: remote videos are NOT downloaded or decoded. YouTube videos cannot be analyzed frame by frame from a link. To perform pose analysis, upload a video file you own or have permission to process.")
        except ValueError as exc:
            st.error(str(exc))

with uploaded:
    f = st.file_uploader("Upload a video (MP4, MOV, AVI)", type=["mp4", "mov", "avi"])
    if f is None:
        st.info("Upload a video to inspect its frames. You may also use the Video Link Preview tab to view a YouTube link.")
    else:
        contents = f.getvalue()
        if len(contents) > 300 * 1024 * 1024:
            st.error("This local demo accepts videos up to 300 MB.")
            st.stop()
        fingerprint = hashlib.sha256(contents).hexdigest()
        if st.session_state.get("video_fingerprint") != fingerprint:
            previous = st.session_state.get("local_video_path")
            if previous:
                try: os.unlink(previous)
                except OSError: pass
            suffix = Path(f.name).suffix.lower()
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(contents)
                st.session_state["local_video_path"] = tmp.name
                st.session_state["video_fingerprint"] = fingerprint
                st.session_state["bio_frame_index"] = 0
        path = Path(st.session_state["local_video_path"])
        try:
            metadata = inspect_video(path)
            st.caption(f"{metadata['width']} x {metadata['height']} pixels · {metadata['fps_reported']:.2f} reported FPS · {metadata['frame_count']} frames")
            if metadata["frame_count"] <= 0:
                st.error("Frame count unavailable. Please convert to constant-frame-rate MP4 and retry.")
            else:
                maximum = metadata["frame_count"] - 1
                col_a,col_b,col_c = st.columns([1,3,1])
                with col_a:
                    if st.button("◀ Previous", disabled=st.session_state.bio_frame_index <= 0):
                        st.session_state.bio_frame_index -= 1
                with col_c:
                    if st.button("Next ▶", disabled=st.session_state.bio_frame_index >= maximum):
                        st.session_state.bio_frame_index += 1
                st.slider("Frame", min_value=0, max_value=maximum, key="bio_frame_index", step=1)
                frame_index = st.session_state.bio_frame_index
                frame, timestamp = get_frame_rgb(path,frame_index)
                st.caption(f"Frame {frame_index} / {maximum} · Decoder timestamp: {timestamp:.1f} ms")
                show_pose = st.toggle("Detect skeleton and 2D joint angles (optional MediaPipe)", value=False)
                if show_pose:
                    try:
                        annotated, angles, status = analyze_pose_frame(frame)
                        st.image(annotated, use_container_width=True)
                        st.caption(status)
                        if angles:
                            st.dataframe([{"Joint":joint,"Angle (degrees)":value} for joint,value in angles.items()],hide_index=True)
                    except (RuntimeError,ImportError) as exc:
                        st.error(str(exc))
                        st.image(frame,use_container_width=True)
                else:
                    st.image(frame,use_container_width=True)
                st.caption("A single frame can support image-plane joint angles, but cannot by itself establish release speed, jump height, shot phases or injury risk.")
        except Exception as exc:
            st.error(f"Video processing failed: {exc}")
