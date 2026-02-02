import pandas as pd
import pyperclip
import webbrowser
import logging
import time
import random

CSV_FILE = "../parser/contacts.csv"
LOG_FILE = "access.log"
PROCESSED_COL = "Processed"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[logging.FileHandler(LOG_FILE), logging.StreamHandler()]
)

logging.info("Starting ultra-fast LinkedIn session (manual pace)")

message_styles = [
    "Hi {name}, I came across your profile and was impressed by your work at {company}. I would love to connect with you",
    "Hello {name}, your background at {company} caught my attention. I'd like to connect and stay in touch.",
    "Hi {name}, I came across your profile and was impressed by your background and role at {company}. I'd like to connect with you"
]

def get_human_like_message(name, company):
    template = random.choice(message_styles)
    msg = template.format(name=name, company=company)
    if random.random() < 0.25:
        endings = [".", "!", "."]
        msg = msg[:-1] + random.choice(endings)
    return msg.strip()

# ─── Load & prepare ───────────────────────────────────────────────────────────
try:
    df = pd.read_csv(CSV_FILE)
except FileNotFoundError:
    print(f"Error: {CSV_FILE} not found.")
    exit(1)

if PROCESSED_COL not in df.columns:
    df[PROCESSED_COL] = 0

print(f"\nProcessing only rows where {PROCESSED_COL} == 0\n")

processed_today = 0
start_time = time.time()

for idx, row in df.iterrows():
    if df.at[idx, PROCESSED_COL] == 1:
        continue

    name    = str(row.get("Name", "")).strip()
    company = str(row.get("Company", "")).strip()
    url     = str(row.get("PublicProfileURL", "")).strip()

    if not url or "linkedin.com" not in url.lower():
        logging.warning(f"Skipping invalid URL for {name}")
        df.at[idx, PROCESSED_COL] = 1
        df.to_csv(CSV_FILE, index=False)
        continue

    message = get_human_like_message(name, company)
    pyperclip.copy(message)

    webbrowser.get('firefox').open_new_tab(url)
    logging.info(f"Opened tab → {name} | {company}")

    print(f"→ {idx+1:2d} | {name} @ {company}  |  msg copied")
    print("  Press ENTER when done...")

    input()  # Waits for you to press ENTER

    df.at[idx, PROCESSED_COL] = 1
    df.to_csv(CSV_FILE, index=False)

    processed_today += 1

    # Tiny jitter only (prevents system overload)
    time.sleep(0.1)

# ─── End ─────────────────────────────────────────────────────────────────────
session_duration = time.time() - start_time
print(f"\nFinished • {processed_today} new • {session_duration/60:.1f} min")
logging.info(f"Session ended • {processed_today} • {session_duration/60:.1f} min")