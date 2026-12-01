from collections import Counter

def main(data):
    csorted = [
        int(k) for k,_ in sorted(
            Counter(data).items(), key = lambda t: t[1], reverse = True
        )
    ]
    most_common  = csorted[ 0] * csorted[ 1] * csorted[ 2]
    least_common = csorted[-1] * csorted[-2] * csorted[-3]

    print(most_common) # PART 1: 11420235
    print(least_common) # PART 2: 54025476

if __name__ == "__main__":
    with open("input.txt", 'r') as file:
    # with open("example.txt", 'r') as file:
        data = file.read().strip().split()
    main(data)
