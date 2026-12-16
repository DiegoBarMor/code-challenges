EAST = 0
NORTH = 1
WEST = 2
SOUTH = 3

GRID_SIZE = 5 # must be odd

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

def calc_spiral_cumsum(threshold: int):
    import numpy as np
    arr = np.zeros((GRID_SIZE, GRID_SIZE))
    middle = GRID_SIZE//2
    for idx in range(1,GRID_SIZE**2+1):
        x,y = get_pos_cartesian(idx)
        i = middle + y
        j = middle + x
        arr[i,j] = idx
        # if point > threshold: return point
    print(arr)

def main(data: str):
    x,y = get_pos_cartesian(pos_spiral = int(data))
    dist_manhattan = abs(x)+abs(y)

    print(dist_manhattan) # PART 1: 419
    print(calc_spiral_cumsum(int(data))) # PART 2:

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip()
    data = Path("input.txt").read_text().strip()
    main(data)
