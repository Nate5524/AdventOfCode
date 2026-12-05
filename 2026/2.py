space = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}

with open("2.txt", "r") as file:
    cur = "r"
    moves = 0
    for nxt in file.readline().strip():
        if nxt == cur:
            moves += 6
        else:
            moves += (space[nxt] - space[cur])%6
        cur = nxt
    print(moves)