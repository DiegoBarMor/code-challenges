import numpy as np

### coordinate system inspired on: https://catlikecoding.com/unity/tutorials/hex-map/part-1/hexagonal-coordinates/cube-diagram.png
DIRECTION: dict[str, tuple[int]] = {
    "n" : ( 0,-1, 1),
    "s" : ( 0, 1,-1),
    "nw": (-1, 0, 1),
    "se": ( 1, 0,-1),
    "ne": ( 1,-1, 0),
    "sw": (-1, 1, 0),
}

def main(data: list[str]):
    dirs = np.array([DIRECTION[d] for d in data])
    coords_visited = np.cumsum(dirs, axis = 0)
    dists = np.max(np.abs(coords_visited), axis = 1)
    print(dists[-1]) # PART 1: 643
    print(max(dists)) # PART 2: 1471

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split(',')
    data = Path("input.txt").read_text().strip().split(',')
    main(data)
