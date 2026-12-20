# %%
import csv
import re
import sys
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from yt_pl import get_video_title
from yarl import URL
from json3_utils import transcript_window
import pandas as pd
from addict import Dict

# %% --------------------------------
# Helpers
# --------------------------------


def to_seconds(t):
    parts = [int(p) for p in t.split(":")]
    while len(parts) < 3:
        parts.insert(0, 0)
    h, m, s = parts
    return h * 3600 + m * 60 + s


def is_valid_document(text):
    """Entire document must be entries + the title, nothing else."""
    if not ENTRY.search(text):
        return False
    rest = ENTRY.sub("", text)
    rest = re.sub(r"(?m)^\d+[ \t]*$", "", rest)  # leftover stray digit lines
    rest = re.sub(r"(?m)^-{3,}[ \t]*$", "", rest)  # --- separators
    rest = rest.lstrip("# ").strip()
    return rest.endswith(DOC_TITLE)


def time_link(name):
    return rf"\[(?P<{name}>\d{{1,2}}:\d{{2}}(?::\d{{2}})?)\]\((?P<{name}_url>\S+?)\)"


def video_id(url):
    return URL(url).query["v"]


# %% --------------------------------
# Regex
# --------------------------------

# newline(s) plus optional stray digit-only lines
GAP = r"[ \t]*\n+(?:\d+[ \t]*\n+)*"


DOC_TITLE = "Questions and Answers During the Video"

SEGMENT_SRC = (
    r"\*\*Response segment (?P<s_num>\d+)[^\n]*\*\*"
    + GAP
    + r"- \*\*Speaker:\*\* (?P<s_speaker>.+)"
    + GAP
    + r"- \*\*Start:\*\* "
    + time_link("s_start")
    + GAP
    + r"- \*\*End:\*\* "
    + time_link("s_end")
    + GAP
    + r"- \*\*Addresses:\*\* (?P<s_addresses>.+)"
    + GAP
    + r"- \*\*Answer:\*\* (?P<s_answer>.+)"
    + GAP
)

ENTRY = re.compile(
    r"(?m)^(?P<number>\d+)\.[ \t]+(?P<title>.+)"
    + GAP
    + r"\*\*Question\*\*"
    + GAP
    + r"- \*\*Speaker:\*\* (?P<q_speaker>.+)"
    + GAP
    + r"- \*\*Start:\*\* "
    + time_link("q_start")
    + GAP
    + r"- \*\*End:\*\* "
    + time_link("q_end")
    + GAP
    + r"- \*\*Question:\*\* (?P<question>.+)"
    + GAP
    + r"\*\*Answer\*\*"
    + GAP
    + r"(?P<answers>(?:No answer found[^\n]*"
    + GAP
    + r")?(?:"
    + SEGMENT_SRC
    + r")*)"
    + r"\*\*Answer status:\*\* "
    + r"(?P<status>(?:Fully answered|Partially answered|No answer found|Reaction only|Uncertain)[^\n]*)"
    + r"(?:\n+\d+[ \t]*(?=\n|\Z))*"  # trailing stray digit lines
)

# Same segment pattern, used on the captured answers block of each entry
SEGMENT = re.compile(SEGMENT_SRC)

# %%
ROOT = Path(
    "/home/safi/Desktop/projects/live-qa-session-experiment/yt_qa_scraper/stage2"
)
# %%
for output_folder in ROOT.glob("output_folder/*_md"):
    # %% --------------------------------
    # Configuration (can be overridden: python md_to_csv.py MD_FOLDER VIDEOS_CSV)
    # --------------------------------

    # if len(sys.argv) > 1:
    #     MD_FOLDER = Path(sys.argv[1])
    # if len(sys.argv) > 2:
    #     ALL_VID_CSV = Path(sys.argv[2])

    MASTER_CSV = output_folder / "all_questions.csv"

    # video id -> title
    # titles = {}
    # with ALL_VID_CSV.open(encoding="utf-8-sig", newline="") as f:
    #     for r in csv.DictReader(f):
    #         titles[video_id(r["url"])] = r.get("title", "")

    # %% --------------------------------
    # Process Markdown files -> one row per question, answers flattened into columns
    # --------------------------------

    BASE_COLUMNS = [
        "Source_File",
        "Video_Title",
        "Video_ID",
        "Number",
        "Question_Title",
        "Q_Speaker",
        "Q_Start",
        "Q_End",
        "Q_Start_Sec",
        "Q_End_Sec",
        "Q_Duration_Sec",
        "Q_Start_Link",
        "Q_End_Link",
        "Question",
        "Answer_Status",
        "Num_Segments",
    ]

    SEG_FIELDS = [
        "Speaker",
        "Start",
        "End",
        "Start_Sec",
        "End_Sec",
        "Duration_Sec",
        "Start_Link",
        "End_Link",
        "Addresses",
        "Answer",
    ]

    all_rows = []
    max_segments = 1

    md_files = sorted(output_folder.glob("*.md"))

    for md_file in md_files:
        print(f"Processing: {md_file.name}")
        text = md_file.read_text(encoding="utf-8")

        if not is_valid_document(text):
            print("  SKIPPED: Invalid Markdown structure")
            continue

        title = get_video_title(ENTRY.search(text)["q_start_url"])

        count = 0
        for m in ENTRY.finditer(text):
            vid = video_id(m["q_start_url"])
            qs, qe = to_seconds(m["q_start"]), to_seconds(m["q_end"])

            row = {
                "Source_File": md_file.name,
                "Video_Title": title,
                "Video_ID": vid,
                "Number": m["number"],
                "Question_Title": m["title"].strip(),
                "Q_Speaker": m["q_speaker"].strip(),
                "Q_Start": m["q_start"],
                "Q_End": m["q_end"],
                "Q_Start_Sec": qs,
                "Q_End_Sec": qe,
                "Q_Duration_Sec": qe - qs,
                "Q_Start_Link": m["q_start_url"],
                "Q_End_Link": m["q_end_url"],
                "Question": m["question"].strip(),
                "Answer_Status": m["status"].strip(),
            }

            n = 0
            for n, s in enumerate(SEGMENT.finditer(m["answers"]), start=1):
                ss, se = to_seconds(s["s_start"]), to_seconds(s["s_end"])
                row.update(
                    {
                        f"A{n}_Speaker": s["s_speaker"].strip(),
                        f"A{n}_Start": s["s_start"],
                        f"A{n}_End": s["s_end"],
                        f"A{n}_Start_Sec": ss,
                        f"A{n}_End_Sec": se,
                        f"A{n}_Duration_Sec": se - ss,
                        f"A{n}_Start_Link": s["s_start_url"],
                        f"A{n}_End_Link": s["s_end_url"],
                        f"A{n}_Addresses": s["s_addresses"].strip(),
                        f"A{n}_Answer": s["s_answer"].strip(),
                    }
                )
            row["Num_Segments"] = n
            max_segments = max(max_segments, n)

            all_rows.append(row)
            count += 1

        print(f"  Entries: {count}")

    # %% --------------------------------
    # Single combined CSV
    # --------------------------------

    columns = list(BASE_COLUMNS)
    for i in range(1, max_segments + 1):
        columns += [f"A{i}_{field}" for field in SEG_FIELDS]

    with MASTER_CSV.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, restval="")
        writer.writeheader()
        writer.writerows(all_rows)

    print("\n------------------------------")
    print("Processing complete!")
    print(f"Markdown files found: {len(md_files)}")
    print(f"Total questions: {len(all_rows)}")
    print(f"Max answer segments in one question: {max_segments}")
    print(f"CSV: {MASTER_CSV}")
    print("------------------------------")

# %%
TRANSCRIPT_ROOT = ROOT / "transcript_folder"

table_1_rows = []
for all_questions_csv in ROOT.glob("output_folder/*/all_questions.csv"):
    all_q = pd.read_csv(all_questions_csv)
    playlist_id = all_questions_csv.parent.name.removesuffix("_md")
    for i, row in all_q.iterrows():
        row = Dict(dict(row))
        Video_ID = row.Video_ID

        transcript_path = TRANSCRIPT_ROOT / f"{playlist_id}/{Video_ID}.en.json3"
        if not transcript_path.exists():
            transcript_path = (
                TRANSCRIPT_ROOT / f"{playlist_id}/{Video_ID}.en-orig.json3"
            )

        if not transcript_path.exists():
            continue

        new_row = Dict()
        new_row.playlist_id = playlist_id
        new_row.video_id = Video_ID
        new_row.data_type = "Question"
        new_row.start_time = row.Q_Start_Sec
        new_row.end_time = row.Q_End_Sec

        new_row.speaker = row.Q_Speaker
        new_row.answer_status = row.Answer_Status

        new_row.transcript = transcript_window(
            transcript_path,
            row.Q_Start_Sec,
            row.Q_End_Sec,
        )
        new_row.generated = row.Question

        table_1_rows.append(new_row)

        for j in range(row.Num_Segments):
            new_row = Dict()
            new_row.playlist_id = playlist_id
            new_row.video_id = Video_ID
            new_row.data_type = "Answer"
            new_row.start_time = row[f"A{j + 1}_Start_Sec"]
            new_row.end_time = row[f"A{j + 1}_End_Sec"]

            new_row.speaker = row[f"A{j + 1}_Speaker"]
            new_row.answer_status = row.Answer_Status

            new_row.transcript = transcript_window(
                transcript_path,
                new_row.start_time,
                new_row.end_time,
            )
            new_row.generated = row[f"A{j + 1}_Answer"]

            table_1_rows.append(new_row)

        # print(transcript_path.exists(), transcript_path)
        # break
# %%
table_1_rows = [dict(d) for d in table_1_rows]
table_1_df = pd.DataFrame(table_1_rows)
table_1_df.to_csv(ROOT / "output_folder" / "table_1.csv")
# %%
