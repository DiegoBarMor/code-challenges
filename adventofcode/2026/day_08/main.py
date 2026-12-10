def main(data):
    seq = data[0].split()[1]
    start = int(data[1].split()[2])
    length = int(data[2].split()[2])

    target_len = start + length
    step = 0
    while len(seq) < target_len:
        seq += seq[step:step+step+1][::-1]
        step += 1

    print(seq[start-1:target_len-1]) # PART 1: rdmrwmhvrwbqhvrd
    print() # PART 2:

if __name__ == "__main__":
    with open("input.txt", 'r') as file:
    # with open("example.txt", 'r') as file:
        data = file.read().strip().splitlines()
    main(data)
