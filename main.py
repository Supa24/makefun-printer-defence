from pathlib import Path
line = Path(__file__).with_name("line.txt").read_text().strip()
print(line)
