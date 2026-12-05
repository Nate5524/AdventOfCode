class DSU:
    def __init__(self):
        self.parent = []
        self.rank = []

    def add(self):  # adds a new singleton element
        i = len(self.parent)
        self.parent.append(i)
        self.rank.append(0)
        return i

    def find(self, i):
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])  # path compression
        return self.parent[i]

    def union(self, x, y):
        xRoot = self.find(x)
        yRoot = self.find(y)
        if xRoot == yRoot:
            return
        if self.rank[xRoot] < self.rank[yRoot]:
            self.parent[xRoot] = yRoot
        elif self.rank[yRoot] < self.rank[xRoot]:
            self.parent[yRoot] = xRoot
        else:
            self.parent[yRoot] = xRoot
            self.rank[xRoot] += 1

with open("8.txt", "r") as file:
    ls = [l.strip().split(",") for l in file]
    pts = [(int(x), int(y), int(z)) for x, y, z in ls]
    dsu = DSU()
