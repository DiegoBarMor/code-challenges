from collections import Counter

def main(data: str):
    count = Counter(data)
    pos = 0
    for i,c in enumerate(data):
        pos += (1 if c == '(' else -1)
        if pos == -1: break

    print(count['('] - count[')']) # PART 1: 232
    print(i+1) # PART 2: 1783

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip()
    data = Path("input.txt").read_text().strip()
    main(data)
