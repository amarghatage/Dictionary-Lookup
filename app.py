from flask import Flask, render_template, request, jsonify
import requests
from bs4 import BeautifulSoup
import logging
import os
import traceback

logging.basicConfig(level=logging.INFO)
app = Flask(__name__, template_folder="templates", static_folder="static")

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
TIMEOUT = 10
CANDIDATE_URLS = [
    "https://www.vocabulary.com/dictionary/{w}",
    "https://www.dictionary.com/browse/{w}",
    "https://www.merriam-webster.com/dictionary/{w}",
    "https://en.wiktionary.org/wiki/{w}"
]

def fetch_text(url):
    try:
        r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        r.raise_for_status()
        text = r.text
        blocked_markers = ['captcha', 'please enable javascript', 'access denied', 'cloudflare']
        if any(m in text[:2000].lower() for m in blocked_markers):
            return None, f"Blocked or JS required at {url}"
        return text, None
    except requests.RequestException as e:
        return None, str(e)

def extract_meaning_from_soup(soup):
    if not soup:
        return None
    candidates = [
        lambda s: s.select_one('meta[name="description"]'),
        lambda s: s.select_one('meta[property="og:description"]'),
        lambda s: s.select_one('.short'),
        lambda s: s.select_one('.quickdef'),
        lambda s: s.select_one('.one-click-content'),
        lambda s: s.select_one('.definition'),
        lambda s: s.select_one('.def'),
        lambda s: s.select_one('.entry .definition'),
        lambda s: s.find('p'),
    ]
    for fn in candidates:
        try:
            el = fn(soup)
        except Exception:
            el = None
        if el:
            if getattr(el, "name", "") == "meta":
                text = el.get("content", "")
            else:
                text = el.get_text(" ", strip=True)
            if text:
                return " ".join(text.split())
    return None

def get_meaning(word):
    if not word:
        return None, None, "No word provided."
    try:
        last_err = None
        for pattern in CANDIDATE_URLS:
            url = pattern.format(w=word)
            logging.info("Fetching %s", url)
            text, err = fetch_text(url)
            if err:
                last_err = err
                continue
            soup = BeautifulSoup(text, "html.parser")
            meaning = extract_meaning_from_soup(soup)
            if meaning:
                return meaning, url, None
            last_err = f"No meaning found at {url}"
        return None, None, last_err or "Meaning not found."
    except Exception:
        logging.exception("Unexpected error in get_meaning")
        return None, None, "Internal error:\n" + traceback.format_exc()

@app.route("/", methods=["GET", "POST"])
def index():
    word = ""
    meaning = None
    source = None
    error = None
    if request.method == "POST":
        word = (request.form.get("word") or "").strip()
        meaning, source, error = get_meaning(word)
    return render_template("index.html", word=word, meaning=meaning, source=source, error=error)

@app.route("/_status", methods=["GET"])
def _status():
    base = os.path.dirname(os.path.abspath(__file__))
    templates_dir = os.path.join(base, "templates")
    static_dir = os.path.join(base, "static")
    info = {
        "cwd": os.getcwd(),
        "app_path": os.path.abspath(__file__),
        "base_dir": base,
        "templates_dir_exists": os.path.isdir(templates_dir),
        "templates_files": sorted(os.listdir(templates_dir)) if os.path.isdir(templates_dir) else None,
        "static_dir_exists": os.path.isdir(static_dir),
        "python_version": os.sys.version,
    }
    return jsonify(info)

if __name__ == "__main__":
    app.run(debug=True)