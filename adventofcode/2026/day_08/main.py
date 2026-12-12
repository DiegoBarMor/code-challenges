def main(data: list[str]):
    seq = data[0].split()[1]
    start = int(data[1].split()[2])
    length = int(data[2].split()[2])

    target_len = start + length
    step = 0
    while len(seq) < target_len:
        seq += seq[step:step+step+1][::-1]
        step += 1

    print(seq[start-1:target_len-1]) # PART 1: rdmrwmhvrwbqhvrd
    print() # PART 2:

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().splitlines()
    data = Path("input.txt").read_text().strip().splitlines()
    main(data)
