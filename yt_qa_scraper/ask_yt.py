# %%
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from pathlib import Path

from bs4 import BeautifulSoup
from urllib.parse import urljoin
import re
import time
from yarl import URL
import pandas as pd

from yt_pl import get_playlist_videos

WAIT_SECONDS = 30
# %%


def ask_yt(yt_video_url, question, output_file, debugger_address="127.0.0.1:9222"):
    # % -----------------------------
    # Connect to existing Edge
    # -----------------------------

    options = Options()
    options.debugger_address = debugger_address

    driver = webdriver.Edge(options=options)
    wait = WebDriverWait(driver, WAIT_SECONDS)

    print("Connected to Edge.")

    # % -----------------------------
    # Open YouTube video
    # -----------------------------

    driver.get(yt_video_url)

    print("Opening video:", driver.title)
    # OUTPUT_FILE = Path() / f"{v_code}.md"

    time.sleep(5)

    # %-----------------------------
    # Find and click Ask
    # -----------------------------

    def find_visible_ask_button(driver):
        buttons = driver.find_elements(By.CSS_SELECTOR, "button[aria-label='Ask']")

        for button in buttons:
            if button.is_displayed() and button.is_enabled():
                return button

        return False

    try:
        ask_button = wait.until(find_visible_ask_button)
        ask_button.click()
        print("Ask panel opened.")

    except TimeoutException:
        print("No Ask button found. Skipping video.")
        return

    print("Ask panel opened.")

    # %-----------------------------
    # Enter question
    # -----------------------------

    question_box = wait.until(
        lambda d: next(
            (
                element
                for element in d.find_elements(
                    By.CSS_SELECTOR, "textarea.chatInputViewModelChatInput"
                )
                if element.is_displayed() and element.is_enabled()
            ),
            False,
        )
    )

    question_box.click()
    question_box.send_keys(question)

    print("Question entered.")

    # %-----------------------------
    # Wait for Send and submit
    # -----------------------------

    send_button = wait.until(
        lambda d: next(
            (
                button
                for button in d.find_elements(
                    By.CSS_SELECTOR, "button[aria-label='Send']"
                )
                if button.is_displayed()
                and button.is_enabled()
                and button.get_attribute("aria-disabled") != "true"
            ),
            False,
        )
    )

    send_button.click()

    print("Question submitted.")

    time.sleep(10)

    # %
    # -----------------------------
    # Extract formatted answer and links
    # -----------------------------

    # Find the YouTube Ask response's Markdown element
    markdown_elements = driver.find_elements(
        By.CSS_SELECTOR,
        "div.ytwYouChatItemViewModelHost markdown-div.ytwMarkdownDivHost",
    )

    if not markdown_elements:
        raise RuntimeError("Could not find the YouTube answer element.")

    # The last response is the latest answer
    answer_element = markdown_elements[-1]

    # Get HTML, not plain text
    html = answer_element.get_attribute("innerHTML")

    soup = BeautifulSoup(html, "html.parser")

    def convert_to_markdown(element):

        if isinstance(element, str):
            return element

        tag = element.name

        # Convert children first
        content = "".join(convert_to_markdown(child) for child in element.children)

        if tag in ("strong", "b"):
            return f"**{content}**"

        if tag in ("em", "i"):
            return f"*{content}*"

        if tag == "a":
            href = element.get("href", "")

            # Convert relative YouTube timestamp links to full URLs
            full_url = urljoin(driver.current_url, href)

            return f"[{content}]({full_url})"

        if tag == "li":
            return f"- {content.strip()}\n"

        if tag == "ul":
            return "\n" + content + "\n"

        if tag == "ol":
            return "\n" + content + "\n"

        if tag == "p":
            return content.strip() + "\n\n"

        return content

    answer_text = convert_to_markdown(soup).strip()
    answer_text = answer_text.replace(
        "https://www.youtube.com/watch?", f"{yt_video_url}&"
    )

    # Save as Markdown
    if len(answer_text) < 90:
        raise RuntimeError("No answer found.")

    pattern = r"(?<![\d:\[])\b\d{2,3}:\d{2}\b"
    matches = re.findall(pattern, answer_text)
    if matches:
        raise RuntimeError("Answer contains time with out link bracket")

    # newline(s) plus optional stray digit-only lines
    GAP = r"[ \t]*\n+(?:\d+[ \t]*\n+)*"

    TIME_LINK = r"\[\d{1,2}:\d{2}(?::\d{2})?\]\(\S+?\)"

    segment = (
        r"\*\*Response segment \d+[^\n]*\*\*"
        + GAP
        + r"- \*\*Speaker:\*\* .+"
        + GAP
        + r"- \*\*Start:\*\* "
        + TIME_LINK
        + GAP
        + r"- \*\*End:\*\* "
        + TIME_LINK
        + GAP
        + r"- \*\*Addresses:\*\* .+"
        + GAP
        + r"- \*\*Answer:\*\* .+"
        + GAP
    )

    pattern = re.compile(
        r"(?m)^\d+\.[ \t]+.+"
        + GAP
        + r"\*\*Question\*\*"
        + GAP
        + r"- \*\*Speaker:\*\* .+"
        + GAP
        + r"- \*\*Start:\*\* "
        + TIME_LINK
        + GAP
        + r"- \*\*End:\*\* "
        + TIME_LINK
        + GAP
        + r"- \*\*Question:\*\* .+"
        + GAP
        + r"\*\*Answer\*\*"
        + GAP
        + r"(?:No answer found[^\n]*"
        + GAP
        + r")?"  # allowed when there is no answer
        + r"(?:"
        + segment
        + r")*"
        + r"\*\*Answer status:\*\* "
        + r"(?:Fully answered|Partially answered|No answer found|Reaction only|Uncertain)[^\n]*"
        + r"(?:\n+\d+[ \t]*(?=\n|\Z))*"  # trailing stray digit lines
    )

    matches = list(pattern.finditer(answer_text))

    rest = pattern.sub("", answer_text)
    rest = re.sub(r"(?m)^\d+[ \t]*$", "", rest)  # leftover stray digit lines
    rest = re.sub(r"(?m)^-{3,}[ \t]*$", "", rest)  # optional --- separators
    rest = rest.lstrip("# ").strip()

    is_valid = bool(matches) and rest.endswith("Questions and Answers During the Video")

    if not is_valid:
        raise RuntimeError("Answer is not valid.")

    output_file.write_text(answer_text, encoding="utf-8")

    # print("\n--- EXTRACTED ANSWER ---\n")
    # print(answer_text)

    # print("\nSaved to:", output_file)

    # %
    # -----------------------------
    # Open a fresh tab and close the original
    # -----------------------------

    original_tab = driver.current_window_handle

    # Open a new tab
    driver.switch_to.new_window("tab")

    # Close the original tab
    driver.switch_to.window(original_tab)
    driver.close()

    # Switch to the new tab
    driver.switch_to.window(driver.window_handles[-1])

    print("Original tab closed. Fresh tab is active.")


# %% -----------------------------
# Configuration
# -----------------------------

if __name__ == "__main__":
    ROOT = Path(
        "/home/safi/Desktop/projects/live-qa-session-experiment/yt_qa_scraper/stage2"
    )
    # VIDEO_URL = "https://www.youtube.com/watch?v=KmjklPj0ob0"
    # v_code = URL(VIDEO_URL).query["v"]
    # QUESTION = "What questions are asked durring this whole lecture?"
    QUESTION = Path("prompt.md").read_text()

    # for csv_path in ROOT.glob("csv_files/*.csv"):
    for playlist_url in [
        "https://www.youtube.com/playlist?list=PLoROMvodv4rOaMFbaqxPDoLWjDaRAdP9D",
        "https://www.youtube.com/playlist?list=PL4O4bXkI-fAd4nB7YYR5F8WitmPxjPeAa",
    ]:
        # PLAYLIST_URL = (
        #     "https://www.youtube.com/playlist?list=PLoROMvodv4rOaMFbaqxPDoLWjDaRAdP9D"
        # )
        playlist_url = URL(playlist_url)

        # csv_path = Path("all_video_lecture_qa_session.csv")
        # csv_path = ROOT / "csv_files/temp_dump_indaba.csv"

        OUTPUT_ROOT = (
            # ROOT / "output_folder" / f"{csv_path.stem.removeprefix('temp_dump_')}_md"
            ROOT / "output_folder" / f"{playlist_url.query['list']}_md"
        )
        OUTPUT_ROOT.mkdir(exist_ok=True, parents=True)
        # # OUTPUT_FILE = Path() / "youtube_answer.txt"
        # OUTPUT_FILE = OUTPUT_ROOT / f"{183:03}_{v_code}.md"

        # ask_yt(VIDEO_URL, QUESTION, OUTPUT_FILE)

        # df = pd.read_csv(csv_path)
        # for i, row in df.iterrows():
        for i, row in enumerate(get_playlist_videos(playlist_url)):
            # url = row.url
            url = row["url"]
            v_code = URL(url).query["v"]
            output_file = OUTPUT_ROOT / f"{i:03}_{v_code}.md"
            if output_file.exists():
                continue

            fail_flag = True
            while fail_flag:
                try:
                    ask_yt(url, QUESTION, output_file)
                    fail_flag = False
                except Exception as e:
                    print(e)
                    fail_flag = True


# %%

"""
microsoft-edge --remote-debugging-port=9222 --user-data-dir="$HOME/.config/edge-yt-automation"
microsoft-edge --headless=new --window-size=1920,1080 --remote-debugging-port=9222 --user-data-dir="$HOME/.config/edge-yt-automation"
"""
