from collections import defaultdict

def iter_selection_masks(n: int):
    if not n:
        yield (); return

    for mask in iter_selection_masks(n-1):
        yield (True,)  + mask
        yield (False,) + mask

TARGET = 150

def main(data: list[str]):
    containers = list(map(int, data))
    nvalidconts = defaultdict(int)
    for combo in iter_selection_masks(len(containers)):
        csum = sum(cont * int(comb) for cont,comb in zip(containers, combo))
        if csum != TARGET: continue
        nvalidconts[sum(combo)] += 1

    possibilities = sum(nvalidconts.values())
    nmin_conts = min(nvalidconts.items(), key = lambda t: t[0])[1]

    print(possibilities) # PART 1: 1638
    print(nmin_conts)    # PART 2: 17

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split()
    data = Path("input.txt").read_text().strip().split()
    main(data)
