"""Validate preview-only public video URLs; never download remote media."""
from __future__ import annotations
from dataclasses import dataclass
from urllib.parse import urlsplit, parse_qs
import ipaddress


@dataclass(frozen=True)
class VideoSource:
    kind: str
    preview_url: str
    analyzable: bool = False


def parse_video_source(raw_url: str) -> VideoSource:
    """Accept HTTPS YouTube URLs and direct HTTPS video URLs for preview only."""
    url = raw_url.strip()
    p = urlsplit(url)
    if p.scheme != "https" or not p.hostname or p.username or p.password or p.port:
        raise ValueError("Provide an HTTPS YouTube or direct video URL without credentials or a custom port.")
    host = p.hostname.rstrip(".").lower()
    try:
        ipaddress.ip_address(host)
    except ValueError:
        pass
    else:
        raise ValueError("IP address URLs are not accepted.")
    if host in {"youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be"}:
        if host == "youtu.be":
            video_id = p.path.strip("/")
        elif p.path == "/watch":
            video_id = parse_qs(p.query).get("v", [""])[0]
        elif p.path.startswith("/shorts/") or p.path.startswith("/live/"):
            video_id = p.path.split("/")[2]
        else:
            raise ValueError("Use a YouTube watch, Shorts, live or youtu.be link.")
        if len(video_id) != 11 or not all(c.isascii() and (c.isalnum() or c in "_-") for c in video_id):
            raise ValueError("The YouTube video ID is invalid.")
        return VideoSource("youtube", f"https://www.youtube.com/watch?v={video_id}")
    if host in {"localhost"} or host.endswith(".local") or host.endswith(".internal"):
        raise ValueError("Local/private hostnames are not accepted.")
    if not p.path.lower().endswith((".mp4", ".mov", ".webm", ".m4v")):
        raise ValueError("Only HTTPS direct .mp4/.mov/.webm/.m4v URLs or YouTube links are supported for preview.")
    return VideoSource("direct", url)
