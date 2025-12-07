import numpy as np
inp = open("input.txt").readlines()
inp = [line.strip() for line in inp]
map = [[0 if c == "." else 1 for c in line] for line in inp]
map = np.array(map)
fk_sum = 0
fk = 0
while True:
    for i in range(map.shape[0]):
        for j in range(map.shape[1]):
            if map[i][j]:
                # 8 neighbours
                n8 = map[max(0, i-1):min(map.shape[0], i+2), max(0, j-1):min(map.shape[1], j+2)]
                count = np.sum(n8) - 1
                if count < 4:
                    fk += 1
                    map[i][j] = 0
    fk_sum += fk
    print(fk_sum)
    if fk == 0:
        break
    fk = 0
print(fk_sum)