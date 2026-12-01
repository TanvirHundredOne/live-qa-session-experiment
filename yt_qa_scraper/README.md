# yt_qa_scraper

Files in this folder are for scraping gemini output for youtube videos via the ask feature added in youtube.

Before starting scraping one needs to launch their browser with custom config and a new profile and login to google with that profile. I used microsoft Edge for this.

```bash
microsoft-edge --remote-debugging-port=9222 --user-data-dir="$HOME/.config/edge-yt-automation"
```

Next after logging in we can close the window and run the browser headless. For debugging the regular code above can still be used.

```bash
microsoft-edge --headless=new --window-size=1920,1080 --remote-debugging-port=9222 --user-data-dir="$HOME/.config/edge-yt-automation"
```

Next slightly change the input of `yt_pl.py` to iterate over either a yt playlist or provided csv file for video images. The prompt being asked is present in the prompt.md file.

Once the outputs are saved, run `md_2_csv.py` pointing it to the scraped outputs folder, to create a csv from the md files.

finally use the `large_file_downloader.py` to download the yt video and transcript.

## commit dec 01, 2026

Added the above mentioned code and output except the video files.
