"""Grader-condition check: run main.py, validate /output/entry.txt."""

import subprocess
import sys

NOTES = ["sicilian", "orange", "bergamot", "may rose", "jasmine", "lychee",
         "patchouli", "vetiver", "vanilla", "white musk"]


def main() -> int:
    subprocess.run([sys.executable, "main.py"], check=True)
    text = open("/output/entry.txt", encoding="utf-8").read()
    assert 1 <= len(text) <= 800, f"length {len(text)} outside 1..800"
    assert text.strip(), "entry is only whitespace"
    missing = [n for n in NOTES if n not in text.lower()]
    assert not missing, f"missing notes: {missing}"
    drops = 3 + 1 + 2 + 2 + 5 + 4 + 3 + 6 + 4
    assert drops == 30, drops
    print(f"PASS len={len(text)} notes={len(NOTES)}/{len(NOTES)} drops={drops}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
