from collections import Counter

def correct(chars: str, func: callable) -> str:
    return func(Counter(chars).items(), key = lambda t: t[1])[0]

def main(data: list[str]):
    corrected_v0 = ''.join(correct(col, max) for col in zip(*data))
    corrected_v1 = ''.join(correct(col, min) for col in zip(*data))

    print(corrected_v0) # PART 1: xdkzukcf
    print(corrected_v1) # PART 2: cevsgyvd

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split()
    data = Path("input.txt").read_text().strip().split()
    main(data)
