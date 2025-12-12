import json
from collections import defaultdict
from pathlib import Path
from src.parser import read_logs

REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

CSV_FILE = REPORT_DIR / "summary.csv"
JSON_FILE = REPORT_DIR / "summary.json"


def create_reports():
    logs = read_logs()
    if not logs:
        print("Hata: Log bulunamadı.")
        return

    total = len(logs)

    by_level = defaultdict(int)
    by_user = defaultdict(lambda: {"total": 0, "errors": 0})
    error_messages = []

    for log in logs:
        by_level[log.level] += 1
        by_user[log.user_id]["total"] += 1
        if log.is_error:
            by_user[log.user_id]["errors"] += 1
            error_messages.append(log.message)

    top_errors = sorted(error_messages, key=len, reverse=True)[:5]

    
    with open(CSV_FILE, "w", encoding="utf-8") as f:
        f.write("level,count\n")
        for lvl, cnt in by_level.items():
            f.write(f"{lvl},{cnt}\n")

    
    summary = {
        "total_logs": total,
        "by_level": dict(by_level),
        "by_user": by_user,
        "top_error_messages": top_errors,
    }

    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print("✓ summary.csv ve summary.json oluşturuldu.")
