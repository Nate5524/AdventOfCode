from collections import defaultdict

with open("6.txt", "r") as file:
    adj = defaultdict(list)
    for line in file:
        a, bs = line.strip().split("-")
        bs = bs.split(",")
        adj[a] += bs
        for b in bs:
            adj[b].append(a)
    
    corners = []
    for u in adj.keys():
        vs = adj[u]
        if len(vs) == 2:
            corners.append(u)
    
    q = [[corners[i]] for i in range(4)]
    seen = [{corners[i]:0} for i in range(4)]
    
    for i in range(4):
        while len(q[i]) > 0:
            u = q[i].pop(0)
            for v in adj[u]:
                if v not in seen[i]:
                    q[i].append(v)
                    seen[i][v] = seen[i][u]+1
    
    same = seen[0]
    for i in range(1,4):
        ks = list(same.keys())
        for k in ks:
            if seen[i][k] != same[k]:
                same.pop(k)
    
    print(list(same.keys())[0])