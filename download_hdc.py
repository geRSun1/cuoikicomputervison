"""Tải các mức mờ HDC2021 của thí nghiệm từ Zenodo. Chỉ cần Python 3.9+."""
import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent / "HDC2021"
CHUNK = 4 * 1024 * 1024


def matches(path, item):
    if not path.is_file() or path.stat().st_size != item["size"]:
        return False
    # So khớp với mã kiểm tra tệp do Zenodo công bố.
    digest = hashlib.md5(usedforsecurity=False)
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(CHUNK), b""):
            digest.update(chunk)
    return digest.hexdigest() == item["md5"]


def fetch(item, folder, verify_only):
    output = folder / item["name"]
    if output.exists() or verify_only:
        if not matches(output, item):
            raise ValueError(f"Thiếu hoặc sai kích thước/MD5 của {output}. Không ghi đè.")
        print(f"Đã xác minh {item['name']}")
        return
    folder.mkdir(parents=True, exist_ok=True)
    if shutil.disk_usage(folder).free < item["size"]:
        raise OSError(f"Không đủ dung lượng cho {output.name}")
    temp = output.with_suffix(".zip.part")
    req = Request(item["url"], headers={"User-Agent": "HDC2021-course-project/1.0"})
    total = 0
    print(f"Đang tải {item['name']} từ Zenodo", flush=True)
    with urlopen(req, timeout=120) as response, temp.open("wb") as stream:
        for chunk in iter(lambda: response.read(CHUNK), b""):
            stream.write(chunk)
            total += len(chunk)
            print(f"\r{total / item['size']:.1%}", end="", flush=True)
    print()
    if not matches(temp, item):
        raise ValueError(f"Tệp tải chưa đạt kiểm tra MD5 hoặc kích thước. Chạy lại để tải lại {temp.name}.")
    temp.rename(output)
    print(f"Đã xác minh {output.name}")


def main():
    items = json.loads((ROOT / "archives.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", nargs="+", type=int, choices=[x["step"] for x in items],
                        help="Chọn mức mờ. Mặc định tải cả 12 mức.")
    parser.add_argument("--out", type=Path, default=ROOT, help="Thư mục chứa ZIP.")
    parser.add_argument("--list", action="store_true", help="Chỉ liệt kê tệp.")
    parser.add_argument("--verify-only", action="store_true", help="Chỉ kiểm tra các tệp đã có.")
    args = parser.parse_args()
    selected = [x for x in items if not args.steps or x["step"] in args.steps]
    print(f"{len(selected)} tệp, {sum(x['size'] for x in selected) / 1e9:.2f} GB")
    for item in selected:
        if args.list:
            print(item["name"], item["url"])
        else:
            fetch(item, args.out, args.verify_only)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
