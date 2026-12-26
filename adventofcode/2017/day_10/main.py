# N_ELEMENTS = 5 # example
N_ELEMENTS = 256 # input

def main(data: list[str]):
    skipsize = 0
    stotal = 0
    ring = list(range(N_ELEMENTS))
    lengths = map(int,data)
    for l in lengths:
        s = (skipsize + l) % len(ring)
        stotal += s
        ring = ring[:l][::-1] + ring[l:]
        ring = ring[s:] + ring[:s]
        skipsize += 1

    srec = len(ring) - (stotal % len(ring))
    recovered = ring[srec:] + ring[:srec]
    print(recovered[0]*recovered[1]) # PART 1: 19591
    print() # PART 2:

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split(',')
    data = Path("input.txt").read_text().strip().split(',')
    main(data)
