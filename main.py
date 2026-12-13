"""Entry point for grader."""
import os
from pathlib import Path

LINE = "The queue for the ATM had devolved into a constitutional monarchy and I was unfortunately elected interim chancellor before withdrawing cash.\n"

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(output_dir) / "entry.txt"
    
    content = LINE
    if not (1 <= len(content) <= 200 and content.strip() and content.count("\n") == 1):
        raise ValueError("Content validation failed")
        
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content, encoding="utf-8")
    
    print("excuse delivered, still late:", len(LINE), "chars")
    print(len(content))

if __name__ == "__main__":
    main()
