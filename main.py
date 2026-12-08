#!/usr/bin/env python3
import os
import stat

ENTRY = "Score 0.42, human: you checked the checkbox, missed the bicycle icon, and whispered “I’m not a bot” — robots never mumble their doubts."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate verification in-program: 1-200 chars, not only whitespace, one line
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "read-back mismatch"
    assert 1 <= len(back) <= 200
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "chmod gate failed"


if __name__ == "__main__":
    main()
