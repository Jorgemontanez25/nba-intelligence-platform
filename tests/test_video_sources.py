import pytest
from nba_intelligence.biomechanics.video_sources import parse_video_source


def test_youtube_watch():
    s=parse_video_source("https://www.youtube.com/watch?v=ABCDEFGHIJK&t=2")
    assert s.kind == "youtube"
    assert s.preview_url == "https://www.youtube.com/watch?v=ABCDEFGHIJK"
    assert not s.analyzable


def test_youtube_short():
    assert parse_video_source("https://youtu.be/ABCDEFGHIJK").kind == "youtube"


def test_direct_mp4():
    assert parse_video_source("https://example.org/clip.mp4").kind == "direct"


@pytest.mark.parametrize("url",[
    "http://example.org/clip.mp4", "https://127.0.0.1/clip.mp4",
    "https://localhost/clip.mp4", "https://example.org/movie",
    "https://evil.youtube.com/watch?v=ABCDEFGHIJK",
    "https://www.youtube.com/watch?v=oops",
    "https://user:pass@example.org/clip.mp4",
])
def test_rejected_urls(url):
    with pytest.raises(ValueError):
        parse_video_source(url)
