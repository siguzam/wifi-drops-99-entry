from pathlib import Path
import os
import shutil


source = Path(__file__).with_name("entry.txt")
text = source.read_text(encoding="utf-8").rstrip("\n")
assert 1 <= len(text) <= 180

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source, output_dir / "entry.txt")
print(len(text))
