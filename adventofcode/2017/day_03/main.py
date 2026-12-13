EAST = 0
NORTH = 1
WEST = 2
SOUTH = 3

def main(data: str):
    pos_spiral = int(data)
    last_square = int(pos_spiral**0.5)
    last_odd_square = last_square if last_square%2 else last_square-1
    prev_layer = last_odd_square // 2
    layer = prev_layer + 1

    start = (prev_layer*2+1)**2
    corner_every = 2*layer

    shifted_sp = pos_spiral - start
    side = shifted_sp // corner_every
    shifted_sp -= corner_every * side

    if side == EAST:
        x = layer
        y = layer - shifted_sp
    elif side == NORTH:
        x = layer - shifted_sp
        y = -layer
    elif side == WEST:
        x = -layer
        y = shifted_sp - layer
    elif side == SOUTH:
        x = shifted_sp - layer
        y = layer

    dist_manhattan = abs(x)+abs(y)

    print(dist_manhattan) # PART 1: 419
    print() # PART 2:

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip()
    data = Path("input.txt").read_text().strip()
    main(data)
