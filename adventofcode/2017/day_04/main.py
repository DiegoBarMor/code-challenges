from collections import Counter

def is_valid_v1(passphrase: str):
    words = passphrase.split()
    return len(words) == len(set(words))

def is_valid_v2(passphrase: str):
    words = passphrase.split()
    anagrams = set(
        tuple(sorted(Counter(word).items())) for word in words
    )
    return len(words) == len(anagrams)

def main(data: list[str]):
    print(sum(map(is_valid_v1, data))) # PART 1: 466
    print(sum(map(is_valid_v2, data))) # PART 2: 251

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().splitlines()
    data = Path("input.txt").read_text().strip().splitlines()
    main(data)
