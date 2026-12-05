import numpy as np

def count_squares(mat: np.ndarray, length: int) -> int:
    kernel = np.zeros((length, length), dtype = bool)
    kernel[ 0,0] = True; kernel[ 0,-1] = True
    kernel[-1,0] = True; kernel[-1,-1] = True

    h,w = mat.shape
    return sum(
        (mat[y0:y0+length, x0:x0+length] & kernel).sum() == 4
        for x0 in range(1+w-length)
        for y0 in range(1+h-length)
    )

def main(data):
    mat = np.array([
        [c == '#' for c in row] for row in data
    ])
    total_squares = sum(count_squares(mat, l) for l in range(2,mat.shape[0]+1))

    print(total_squares) # PART 1: 405
    print() # PART 2:

if __name__ == "__main__":
    with open("input.txt", 'r') as file:
    # with open("example.txt", 'r') as file:
        data = file.read().strip().split()
    main(data)
