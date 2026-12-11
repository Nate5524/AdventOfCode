with open("3.txt", "r") as file:
    g = file.read().splitlines()
    R = len(g)
    C = len(g[0])
    total = 0
    for r in range(R):
        for c in range(C):
            for k in range(1, min(R, C)-max(r,c)):
                if g[r][c] == "#" and g[r+k][c] == "#" and g[r][c+k] == "#" and g[r+k][c+k] == "#":
                    total += 1
    print(total)