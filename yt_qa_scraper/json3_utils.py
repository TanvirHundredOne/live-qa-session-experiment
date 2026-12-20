# %%
import json
from pathlib import Path
import pandas as pd
# %%

# json3_path = Path(
#     # "/home/safi/Desktop/projects/live-qa-session-experiment/yt_qa_scraper/stage2/transcript_folder/caltech_lfd/Dc0sr0kdBVI.en-orig.json3"
#     "/home/safi/Desktop/projects/live-qa-session-experiment/Lecture 07 - The VC Dimension [Dc0sr0kdBVI].en.json3"
# )
# transcript_dict = json.loads(json3_path.read_text())
# print(json.dumps(transcript_dict, indent=4))
# %%


def transcript_window(json3_file: Path, start_sec: int, end_sec: int):
    """Extract transcript text for a time window (seconds)."""

    data = json.loads(json3_file.read_text())

    start_ms = start_sec * 1000
    end_ms = end_sec * 1000

    pieces = []

    for event in data.get("events", []):
        event_start = event.get("tStartMs")
        if event_start is None:
            continue

        for seg in event.get("segs", []):
            text = seg.get("utf8", "")
            seg_start = event_start + seg.get("tOffsetMs", 0)

            # Include segments whose start falls inside the window
            if start_ms <= seg_start < end_ms:
                pieces.append(text)

    return "".join(pieces).strip()


# %%

# print(transcript_window(json3_path, 1428, 1481))

# %%
