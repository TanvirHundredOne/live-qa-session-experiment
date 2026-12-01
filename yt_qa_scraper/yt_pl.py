# %%
import yt_dlp


# %%
def get_playlist_videos(playlist_url):

    options = {
        "extract_flat": "in_playlist",
        "quiet": True,
        "skip_download": True,
        "ignoreerrors": True,
    }

    videos = []

    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(str(playlist_url), download=False)

        for index, entry in enumerate(info.get("entries", []), start=1):
            if not entry:
                continue

            video_id = entry.get("id")

            if not video_id:
                continue

            videos.append(
                {
                    "number": index,
                    "title": entry.get("title", "Unknown title"),
                    "url": f"https://www.youtube.com/watch?v={video_id}",
                }
            )

    return videos


def get_video_title(url):
    opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
    }

    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info.get("title")


# %% Example
if __name__ == "__main__":
    playlist_url = (
        "https://www.youtube.com/playlist?list=PLoROMvodv4rOaMFbaqxPDoLWjDaRAdP9D"
    )

    videos = get_playlist_videos(playlist_url)

    for video in videos:
        print(f"{video['number']}. {video['title']}")
        print(video["url"])
        print(get_video_title(video["url"]))
        print(video["title"])
        print()

# %%
