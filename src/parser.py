import re
from datetime import datetime
from pathlib import Path
from src.models import LogRecord

DATA_DIR = Path("data")
APP_LOG_FILE = DATA_DIR / "app.log"

LOG_REGEX = re.compile(
    r"\[(?P<ts>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]\s+"
    r"(?P<level>INFO|WARNING|ERROR)\s+"
    r"\(user_id=(?P<uid>\d+), post_id=(?P<pid>\d+)\):\s+"
    r"(?P<msg>.+)"
)


def parse_log_line(line: str) -> LogRecord | None:
    m = LOG_REGEX.match(line)
    if not m:
        return None

    ts = datetime.strptime(m.group("ts"), "%Y-%m-%d %H:%M:%S")

    return LogRecord(
        timestamp=ts,
        level=m.group("level"),
        user_id=int(m.group("uid")),
        post_id=int(m.group("pid")),
        message=m.group("msg"),
    )


def read_logs():
    if not APP_LOG_FILE.exists():
        print("Hata: app.log bulunamadı. Önce --generate çalıştırın.")
        return []

    logs = []
    for line in APP_LOG_FILE.read_text(encoding="utf-8").splitlines():
        record = parse_log_line(line)
        if record:
            logs.append(record)

    return logs
