"""Write one fortune cookie line for a person living in 2026 to /output/entry.txt."""
import os

FORTUNE = "Everyone will see your highlights; let a few people see your Tuesdays."
LIMIT = 80


def write_fortune(text: str) -> str:
    text = text.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"fortune is {len(text)} characters; the slip holds 1 to {LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


if __name__ == "__main__":
    print(write_fortune(FORTUNE))
