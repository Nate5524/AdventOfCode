with open("3.txt", "r") as file:
    g = file.read().splitlines()
    R = len(g)
    C = len(g[0])
    total = 0
    for r in range(R):
        for c in range(C):
            for k in range(1, min(R, C)-max(r,c)):
                for s in range(k):
                    if g[r][c+s] == "#" and g[r+k-s][c] == "#" and g[r+s][c+k] == "#" and g[r+k][c+k-s] == "#":
                        total += 1
    print(total)
