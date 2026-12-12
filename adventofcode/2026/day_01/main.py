from collections import Counter

def main(data: list[str]):
    csorted = [
        int(k) for k,_ in sorted(
            Counter(data).items(), key = lambda t: t[1], reverse = True
        )
    ]
    most_common  = csorted[ 0] * csorted[ 1] * csorted[ 2]
    least_common = csorted[-1] * csorted[-2] * csorted[-3]

    print(most_common) # PART 1: 11420235
    print(least_common) # PART 2: 54025476

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split()
    data = Path("input.txt").read_text().strip().split()
    main(data)
