from collections import Counter

with open("1.txt", "r") as file:
    counts = Counter(file.readlines())
    vals = [int(x[0]) for x in counts.most_common()[:-4:-1]]
    print(vals[0]*vals[1]*vals[2])