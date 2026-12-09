import os
from pathlib import Path

ENTRY = "Bloom sliced scallions in hot oil until they crackle golden, then pour the fragrant, sizzling oil over the noodles so every strand glistens like a restaurant bowl."

def main():
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
