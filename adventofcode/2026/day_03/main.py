import numpy as np

def count_squares(mat: np.ndarray, length: int, rot: int) -> int:
    def is_square(submat: np.ndarray) -> bool: return all((
        submat[     0,rot], submat[ rot,    -1],
        submat[-1-rot,  0], submat[  -1,-1-rot],
    ))
    h,w = mat.shape
    return sum(
        is_square(mat[y0:y0+length, x0:x0+length])
        for x0 in range(1+w-length)
        for y0 in range(1+h-length)
    )

def main(data: list[str]):
    mat = np.array([
        [c == '#' for c in row] for row in data
    ])
    kernel_sizes = tuple(range(2,mat.shape[0]+1))
    nsquares_orig = sum(count_squares(mat, l, 0) for l in kernel_sizes)
    nsquares_allrots = sum(
        count_squares(mat, l, rot)
        for l in kernel_sizes for rot in range(l-1)
    )

    print(nsquares_orig) # PART 1: 405
    print(nsquares_allrots) # PART 2: 2433

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split()
    data = Path("input.txt").read_text().strip().split()
    main(data)
