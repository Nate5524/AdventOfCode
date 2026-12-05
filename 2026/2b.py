from collections import Counter

order = "rvbgyo"

with open("2.txt", "r") as file:
    counts = Counter(file.readline().strip())
    moves = 0
    for c in order:
        moves += counts[c]*6 - 1
    print(moves+1)