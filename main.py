import os
from pathlib import Path

SENTENCE = "I watched you sprint with coffee sloshing and one shoelace flapping, so I sped up to teach you that punctuality loves an early arrival."

def main() -> None:
    assert SENTENCE.endswith(".")
    assert SENTENCE.count(".") == 1
    assert len(SENTENCE) <= 160
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(SENTENCE + "\n", encoding="utf-8")
    print(output_path)
    print(SENTENCE)

if __name__ == "__main__":
    main()
