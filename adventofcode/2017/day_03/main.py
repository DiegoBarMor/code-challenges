import numpy as np

EAST = 0
NORTH = 1
WEST = 2
SOUTH = 3

GRID_SIZE = 9 # must be odd

def get_pos_cartesian(pos_spiral: int) -> int:
    if pos_spiral == 1: return 0,0

    last_square = int(pos_spiral**0.5)
    last_odd_square = last_square if last_square%2 else last_square-1

    prev_layer = last_odd_square // 2
    layer = prev_layer + 1
    if pos_spiral == last_odd_square**2: return prev_layer, prev_layer

    start = (prev_layer*2+1)**2
    corner_every = 2*layer

    pos = pos_spiral - start
    side = pos // corner_every
    pos -= corner_every * side

    if side == EAST : return        layer, layer - pos
    if side == NORTH: return  layer - pos,      -layer
    if side == WEST : return       -layer, pos - layer
    if side == SOUTH: return  pos - layer,       layer

def cumsum_minikernel(grid: np.ndarray, ic: int, jc: int) -> int:
    i0 = max(0, ic-1)        ; j0 = max(0, jc-1)
    i1 = min(ic+2, GRID_SIZE); j1 = min(jc+2, GRID_SIZE)
    return np.sum(grid[i0:i1,j0:j1])

def calc_spiral_cumsum(threshold: int):
    arr = np.zeros((GRID_SIZE, GRID_SIZE), dtype = int)
    middle = GRID_SIZE//2
    arr[middle, middle] = 1

    for idx in range(2,GRID_SIZE**2+1):
        x,y = get_pos_cartesian(idx)
        i = middle + y
        j = middle + x
        cs = cumsum_minikernel(arr, i, j)
        if cs > threshold: return cs
        arr[i,j] = cs

def main(data: str):
    x,y = get_pos_cartesian(pos_spiral = int(data))
    dist_manhattan = abs(x)+abs(y)

    print(dist_manhattan) # PART 1: 419
    print(calc_spiral_cumsum(int(data))) # PART 2: 295229

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip()
    data = Path("input.txt").read_text().strip()
    main(data)
