def do_even_div(row: list[int]) -> int:
    for i,num in enumerate(row[:-1]):
        for div in row[i+1:]:
            if not num % div: return num // div

def main(data: list[str]):
    nums: list[list[int]] = [
        sorted(map(int, line.split()), reverse = True)
        for line in data
    ]
    total_dists = sum(row[0] - row[-1] for row in nums)
    total_divs = sum(map(do_even_div, nums))

    print(total_dists) # PART 1: 41919
    print(total_divs) # PART 2: 303

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().splitlines()
    data = Path("input.txt").read_text().strip().splitlines()
    main(data)
