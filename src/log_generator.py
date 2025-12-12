import json
import random
from datetime import datetime
from pathlib import Path

DATA_DIR = Path("data")
RAW_POSTS_FILE = DATA_DIR / "raw_posts.json"
APP_LOG_FILE = DATA_DIR / "app.log"


LEVELS = ["INFO", "WARNING", "ERROR"]


def generate_log_line(post: dict) -> str:
    level = random.choice(LEVELS)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    user_id = post.get("userId")
    post_id = post.get("id")
    message = post.get("body") or post.get("title")
    return f"[{timestamp}] {level} (user_id={user_id}, post_id={post_id}): {message}"


def generate_all_logs():
    if not RAW_POSTS_FILE.exists():
        print("Hata: raw_posts.json bulunamadı. Önce --fetch komutunu çalıştırın.")
        return

    posts = json.loads(RAW_POSTS_FILE.read_text(encoding="utf-8"))

    with open(APP_LOG_FILE, "w", encoding="utf-8") as f:
        for p in posts:
            f.write(generate_log_line(p) + "\n")

    print("✓ app.log başarıyla oluşturuldu.")
