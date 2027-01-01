# N_ELEMENTS = 5 # example
N_ELEMENTS = 256 # input

INPUT_SUFFIX = (17, 31, 73, 47, 23)
N_REPEATS_V2 = 64
CHUNK_SIZE = 16

STOTAL = 0

def str2ascii(s: str) -> tuple[int]:
    return tuple(map(ord, s))

def init_ring() -> tuple[int]:
    return tuple(range(N_ELEMENTS))

def init_lenghts(data: str) -> tuple[int]:
    return str2ascii(data) + INPUT_SUFFIX

def xor_chunk(chunk: tuple[int]) -> int:
    out = 0
    for n in chunk: out ^= n
    return out

def _knot_hash_cycle(ring: tuple[int], lengths: tuple[int], skip: int = 0):
    global STOTAL
    for l in lengths:
        s = (skip + l) % len(ring)
        STOTAL += s
        ring = ring[:l][::-1] + ring[l:]
        ring = ring[s:] + ring[:s]
        skip += 1
    srec = len(ring) - (STOTAL % len(ring))
    recovered = ring[srec:] + ring[:srec]
    return recovered, ring

def knot_hash(ring: tuple[int], lengths: tuple[int]):
    global STOTAL; STOTAL = 0
    for i in range(N_REPEATS_V2):
        sparse, ring = _knot_hash_cycle(ring, lengths, skip = i*len(lengths))

    nchunks = N_ELEMENTS // CHUNK_SIZE
    dense = (xor_chunk(sparse[i*CHUNK_SIZE:(i+1)*CHUNK_SIZE]) for i in range(nchunks))
    return ''.join(f"{n:02x}" for n in dense)

def main(data: str):
    ring = init_ring()
    lengths = map(int,data.split(','))
    knot_v1,_ = _knot_hash_cycle(ring, lengths)

    knot_v2 = knot_hash(ring, init_lenghts(data))

    print(knot_v1[0]*knot_v1[1]) # PART 1: 19591
    print(knot_v2) # PART 2: 62e2204d2ca4f4924f6e7a80f1288786

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip()
    data = Path("input.txt").read_text().strip()
    main(data)
