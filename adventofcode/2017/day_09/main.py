import re

def main(data: str):
    buffer = re.sub("!.", "", data)
    len_with_garbage = len(buffer) - sum(c == '>' for c in buffer)*2
    buffer = re.sub("<.*?>", "", buffer)
    len_garbage = len_with_garbage - len(buffer)

    score = 0
    depth = 0
    for c in buffer:
        if c == '{':
            depth += 1
            score += depth
        elif c == '}':
            depth -= 1

    print(score) # PART 1: 7640
    print(len_garbage) # PART 2: 4368

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip()
    data = Path("input.txt").read_text().strip()
    main(data)
