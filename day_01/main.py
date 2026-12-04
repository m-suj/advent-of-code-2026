


with open("input.txt") as file:
    max_l = [-1, -1, -1]
    mi_l = [0, 0, 0]
    l: dict[int: int] = {}
    
    for line in file:
        n = int(line[:-1])
        try:
            l[n] += 1
        except:
            l[n] = 1

    l = [(k, v) for k, v in sorted(l.items(), key=lambda item: item[1])]
    print(l[0][0]*l[1][0]*l[2][0])

    # for k, v in l.items():
    #     if v > max_l[0]:
    #         max_l[0] = v
    #         max_l.sort()
