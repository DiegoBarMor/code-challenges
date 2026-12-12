def main(data: list[str]):
    print() # PART 1:
    print() # PART 2:

if __name__ == "__main__":
    from pathlib import Path
    data = Path("example.txt").read_text().strip().split()
    # data = Path("input.txt").read_text().strip().split()
    main(data)
