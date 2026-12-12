with open("4.txt", "r") as file:
    total = 0
    for line in file.read().splitlines():
        for n in range(1,len(line)+1):            
            for o in range(n):
                s = {line[i] for i in range(o, len(line), n)}
                if len(s) > 2 or (len(s)==2 and "?" not in s):
                    break
            else:
                total += n
                break
    print(total)