import argparse
from src.fetcher import fetch_posts
from src.log_generator import generate_all_logs
from src.report import create_reports


def main():
    parser = argparse.ArgumentParser(description="Log işleme aracı")

    parser.add_argument("--fetch", action="store_true", help="API'den postları çek ve kaydet")
    parser.add_argument("--generate", action="store_true", help="raw_posts.json dosyasından app.log üret")
    parser.add_argument("--analyze", action="store_true", help="app.log dosyasını çözümle ve rapor oluştur")

    args = parser.parse_args()

    if args.fetch:
        fetch_posts()

    if args.generate:
        generate_all_logs()

    if args.analyze:
        create_reports()


if __name__ == "__main__":
    main()
