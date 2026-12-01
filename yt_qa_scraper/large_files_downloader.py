# %%
import random
import time
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pandas as pd
from addict import Dict
from yarl import URL
from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError
from yt_pl import get_playlist_videos


# %%
def video_code(url):
    """Extract the 11-character video ID from a youtube.com or youtu.be link."""
    return URL(url).query["v"]


def download_240p(url, folder):
    """Download a YouTube video at 240p to <folder>/<video_code>.mp4 and return the path."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)

    out = folder / f"{video_code(url)}.mp4"
    if out.exists():
        return out  # already downloaded

    opts = {
        # prefer exactly 240p, fall back to the best available at or below 240p
        "format": "bv*[height<=240]+ba/b[height<=240]/worst",
        "merge_output_format": "mp4",
        "outtmpl": str(folder / "%(id)s.%(ext)s"),
        "quiet": True,
        "ffmpeg_location": "/usr/bin/ffmpeg",
        "noplaylist": True,
    }
    with YoutubeDL(opts) as ydl:
        ydl.download([url])

    return out


def download_transcript(url, folder, langs=("en-orig"), max_tries=5):
    """Download captions as json3. Returns the path, or None if unavailable / still blocked."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    vid = video_code(url)

    def find():
        files = sorted(folder.glob(f"{vid}.*.json3"))
        return files[0] if files else None

    if find():
        return find()

    for lang in langs:
        opts = {
            "skip_download": True,
            "writesubtitles": False,
            "writeautomaticsub": True,
            "subtitleslangs": ["en-orig"],
            "subtitlesformat": "json3",
            "outtmpl": str(folder / "%(id)s"),
            "quiet": False,
            "verbose": True,
            "noplaylist": True,
        }

        for attempt in range(max_tries):
            try:
                with YoutubeDL(opts) as ydl:
                    ydl.download([url])
                break  # request went through (file may or may not exist)
            except DownloadError as e:
                if "429" not in str(e):
                    print(f"{vid} [{lang}]: {e}")
                    break  # a different error, so retrying won't help
                wait = 60 * 2**attempt + random.uniform(0, 10)  # 60s, 120s, 240s...
                print(
                    f"{vid}: rate limited, waiting {wait:.0f}s (try {attempt + 1}/{max_tries})"
                )
                time.sleep(wait)
        else:
            return None  # still blocked after all retries

        if find():
            return find()

    return None


# %%

# %%
root_csv_path = Path(
    "/home/safi/Desktop/projects/live-qa-session-experiment/yt_qa_scraper/stage2/csv_files"
)
root_video_folder = Path(
    "/home/safi/Desktop/projects/live-qa-session-experiment/yt_qa_scraper/stage2/video_folder"
)
root_transcript_folder = Path(
    "/home/safi/Desktop/projects/live-qa-session-experiment/yt_qa_scraper/stage2/transcript_folder"
)

# for playlist_url in [
#     "https://www.youtube.com/playlist?list=PLoROMvodv4rOaMFbaqxPDoLWjDaRAdP9D",
#     "https://www.youtube.com/playlist?list=PL4O4bXkI-fAd4nB7YYR5F8WitmPxjPeAa",
# ]:
for csv_path in root_csv_path.glob("**/*.csv"):
    # csv_path = Path(
    #     "/home/safi/Desktop/projects/live-qa-session-experiment/yt_qa_scraper/stage2/csv_files/temp_dump_caltech_lfd.csv"
    # )
    df = pd.read_csv(csv_path)
    # %%

    video_folder = root_video_folder / csv_path.stem.removeprefix("temp_dump_")
    transcript_folder = root_transcript_folder / csv_path.stem.removeprefix(
        "temp_dump_"
    )

    # video_folder = root_video_folder / URL(playlist_url).query["list"]
    # transcript_folder = root_transcript_folder / URL(playlist_url).query["list"]

    video_folder.mkdir(parents=True, exist_ok=True)
    transcript_folder.mkdir(parents=True, exist_ok=True)

    # %%

    # for i, row in enumerate(get_playlist_videos(playlist_url)):
    for i, row in df.iterrows():
        row = Dict(dict(row))
        url = row.url
        try:
            # download_240p(url, video_folder)
            download_transcript(url, transcript_folder)
        # break
        except Exception as e:
            continue

# %%
