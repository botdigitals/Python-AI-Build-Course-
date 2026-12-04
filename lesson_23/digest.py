# digest.py: the Daily Digest Bot (Lesson 23)

import os, re, json, time, html, textwrap
import smtplib, ssl
from datetime import datetime, timezone
from email.message import EmailMessage
from typing import Literal

import gspread
import requests
from defusedxml import ElementTree as ET
from google import genai
from google.genai import types
from pydantic import BaseModel, Field


def secret(name):
    value = os.environ.get(name)
    if value:
        return value
    try:
        from google.colab import userdata
    except ImportError:
        raise KeyError(name + " is not set") from None
    return userdata.get(name)


NAMES = [
    "GEMINI_API_KEY",
    "GOOGLE_SERVICE_ACCOUNT_JSON",
    "SHEET_ID",
    "GMAIL_ADDRESS",
    "GMAIL_APP_PASSWORD",
]
for name in NAMES:
    try:
        print(name, "found:", bool(secret(name)))
    except Exception as e:
        print(name, "MISSING:", type(e).__name__)


from importlib.metadata import version

os.environ["GEMINI_API_KEY"] = secret("GEMINI_API_KEY")
MODEL = "gemini-3.6-flash"
FEED_URL = "https://blog.python.org/rss.xml"
MAX_ITEMS = 5
MAX_TEXT = 400

client = genai.Client(
    http_options=types.HttpOptions(
        timeout=40000,
        retry_options=types.HttpRetryOptions(attempts=1),
    )
)


def show(text, width=70):
    for line in str(text).splitlines():
        print(textwrap.fill(line, width) if line.strip() else "")


def with_retry(func, tries=2, wait=3):
    for n in range(1, tries + 1):
        try:
            return func()
        except Exception:
            if n == tries:
                raise
            time.sleep(wait)


FALLBACK = [
    {
        "title": "Made-up post: Tool 9.1 is released",
        "text": "Version 9.1 fixes 12 bugs and adds a command.",
        "link": "https://example.com/made-up-1",
        "date": "Mon, 01 Jan 2024",
    },
    {
        "title": "Made-up post: Meetup in Lahore",
        "text": "A free meetup for beginners on 5 March.",
        "link": "https://example.com/made-up-2",
        "date": "Tue, 02 Jan 2024",
    },
    {
        "title": "Made-up post: New docs are online",
        "text": "The guide has a new page about files.",
        "link": "https://example.com/made-up-3",
        "date": "Wed, 03 Jan 2024",
    },
]


def clean(text):
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = html.unescape(text)
    return " ".join(text.split())[:MAX_TEXT]


def collect(url=FEED_URL, limit=MAX_ITEMS):
    try:
        agent = {"User-Agent": "digest-demo"}
        r = requests.get(url, timeout=20, headers=agent)
        r.raise_for_status()
        root = ET.fromstring(r.content)
        items = []
        for node in root.iter("item"):
            title = clean(node.findtext("title"))
            if not title:
                continue
            items.append({
                "title": title,
                "text": clean(node.findtext("description")),
                "link": (node.findtext("link") or "").strip(),
                "date": (node.findtext("pubDate") or "").strip(),
            })
            if len(items) == limit:
                break
        if not items:
            raise ValueError("no items in the feed")
        return items, "live feed"
    except Exception as e:
        print("feed failed:", type(e).__name__, str(e)[:60])
        return FALLBACK[:limit], "made-up fallback"


class Note(BaseModel):
    summary: str = Field(
        description="One sentence, 30 words at most."
    )
    topic: Literal["release", "community", "docs", "other"]
    importance: Literal["low", "medium", "high"]


RULES = (
    "You write short notes about blog posts. "
    "Use only facts written in the text. Never guess."
)


def check(note, source):
    problems = []
    words = len(note.summary.split())
    if words < 3 or words > 40:
        problems.append(f"summary has {words} words")
    for num in re.findall(r"\d+(?:\.\d+)*", note.summary):
        if num not in source:
            problems.append(f"number {num} is not in the text")
    return problems


def make_note(item):
    source = item["title"] + ". " + item["text"]
    result = client.interactions.create(
        model=MODEL,
        system_instruction=RULES,
        input="Write the note for this post.\n\n" + source,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Note.model_json_schema(),
        },
    )
    note = Note.model_validate_json(result.output_text)
    problems = check(note, source)
    if problems:
        raise ValueError("; ".join(problems))
    return note


def make_notes(items, limit_s=200, pause=2):
    start = time.time()
    notes, failed = [], 0
    for item in items:
        if time.time() - start > limit_s:
            print("time limit reached, stopping")
            break
        try:
            note = with_retry(lambda: make_note(item))
            notes.append((item, note))
            failed = 0
        except Exception as e:
            failed += 1
            name = type(e).__name__
            print("skipped:", item["title"][:28], name)
            if failed == 2:
                print("2 failures in a row, stopping")
                break
        time.sleep(pause)
    return notes


FILES = ["gpt_model.py", "model.pt", "config.json", "vocab.json"]
MODEL_URL = (
    "https://raw.githubusercontent.com/"
    "botdigitals/Python-AI-Build-Course-/main/model/"
)


def own_snippet(prompt="The news ", length=160):
    try:
        import urllib.request
        for name in FILES:
            urllib.request.urlretrieve(MODEL_URL + name, name)
        from gpt_model import load_model, generate_text
        model, enc, dec, cfg = load_model(".", "cpu")
        text = generate_text(
            model, enc, dec, cfg, prompt, length,
            temperature=0.8, seed=3,
        )
        return " ".join(text.split())
    except Exception as e:
        return "(snippet skipped: " + type(e).__name__ + ")"


HEADER = [
    "date_utc", "title", "topic",
    "importance", "summary", "link",
]


def open_tab():
    info = json.loads(secret("GOOGLE_SERVICE_ACCOUNT_JSON"))
    gc = gspread.service_account_from_dict(info)
    sheet = gc.open_by_key(secret("SHEET_ID"))
    try:
        ws = sheet.worksheet("digest")
    except gspread.WorksheetNotFound:
        ws = sheet.add_worksheet("digest", rows=500, cols=6)
        ws.append_row(HEADER)
    return ws


def save_rows(ws, notes):
    rows = ws.get_all_values()
    seen = {r[5] for r in rows[1:] if len(r) > 5}
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    new = []
    for item, note in notes:
        key = item["link"] or item["title"]
        if key in seen:
            continue
        seen.add(key)
        new.append([
            today, item["title"], note.topic,
            note.importance, note.summary, key,
        ])
    if new:
        ws.append_rows(new, value_input_option="RAW")
    return len(new), len(notes) - len(new)


def build_email(notes, snippet):
    me = secret("GMAIL_ADDRESS")
    lines = ["Your daily digest", ""]
    for item, note in notes:
        lines.append(item["title"])
        lines.append(f"[{note.topic}, {note.importance}] "
                     + note.summary)
        lines.append(item["link"])
        lines.append("")
    lines.append("From our own tiny model (basic quality):")
    lines.append(snippet)
    msg = EmailMessage()
    msg["Subject"] = f"Daily digest: {len(notes)} notes"
    msg["From"] = me
    msg["To"] = me
    msg.set_content("\n".join(lines))
    return msg


def send_report(message):
    me = secret("GMAIL_ADDRESS")
    password = secret("GMAIL_APP_PASSWORD").replace(" ", "")
    if message["To"] != me or message["Cc"] or message["Bcc"]:
        raise ValueError("blocked: this bot emails only you")
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(
        "smtp.gmail.com", 465, context=context, timeout=30
    ) as server:
        server.login(me, password)
        server.send_message(message)
    print("email sent to your own address")


def run_digest():
    t0 = time.time()
    status = {}
    items, source = collect()
    status["source"] = source
    status["items"] = len(items)
    notes = make_notes(items)
    status["notes"] = len(notes)
    if not notes:
        print("no notes, so nothing is saved or sent")
        status["ok"] = False
        return status
    snippet = own_snippet()
    status["own_snippet"] = not snippet.startswith("(")
    added, skipped = save_rows(open_tab(), notes)
    status["rows_added"] = added
    status["rows_skipped"] = skipped
    send_report(build_email(notes, snippet))
    status["email_sent"] = True
    status["seconds"] = round(time.time() - t0)
    status["ok"] = True
    return status


if __name__ == "__main__":
    result = run_digest()
    print(result)
    if not result["ok"]:
        raise SystemExit(1)
