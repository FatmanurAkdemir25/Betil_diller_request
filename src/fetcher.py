import json
import requests
from pathlib import Path

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

RAW_POSTS_FILE = DATA_DIR / "raw_posts.json"


def fetch_posts(limit: int = 100) -> list[dict]:

    url = "https://jsonplaceholder.typicode.com/posts"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
    except requests.exceptions.Timeout:
        print("Hata: Sunucuya bağlanırken zaman aşımı oluştu.")
        return []
    except requests.exceptions.HTTPError:
        print("Hata: Sunucu isteği reddetti.")
        return []
    except Exception as e:
        print(f"Beklenmeyen hata: {e}")
        return []

    try:
        posts = response.json()
    except ValueError:
        print("Hata: Sunucudan geçersiz JSON verisi geldi.")
        return []

    posts = posts[:limit]

    try:
        with open(RAW_POSTS_FILE, "w", encoding="utf-8") as f:
            json.dump(posts, f, indent=2, ensure_ascii=False)
        print("✓ raw_posts.json başarıyla kaydedildi.")
    except Exception:
        print("Hata: raw_posts.json dosyası yazılamadı.")

    return posts
