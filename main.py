from pathlib import Path
print(Path(__file__).with_name("line.txt").read_text().strip())
