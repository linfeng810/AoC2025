inp = open("input.txt").read().strip().split("\n")
inp = [line.split(',') for line in inp]
bxs = [list(map(int, line)) for line in inp]
print(len(bxs))

import numpy as np
dist = np.zeros((len(bxs), len(bxs)), dtype=int) + np.inf

for i in range(len(bxs)):
    for j in range(i+1, len(bxs)):
        dist[i, j] = np.sqrt((bxs[i][0]-bxs[j][0])**2 + (bxs[i][1]-bxs[j][1])**2
                             + (bxs[i][2]-bxs[j][2])**2)

unpicked = list(range(len(bxs)))
nconects = 0
circts = []
max_dt_len = 0
while max_dt_len < len(bxs):
    min_idx = np.argmin(dist)
    row, col = np.unravel_index(min_idx, dist.shape)
    if col in unpicked and row in unpicked:
        circts.append([row, col])
        del unpicked[unpicked.index(row)]
        del unpicked[unpicked.index(col)]
    elif row in unpicked and col not in unpicked:
        for ct in circts:
            if col in ct:
                ct.append(row)
                del unpicked[unpicked.index(row)]
    elif col in unpicked and row not in unpicked:
        for ct in circts:
            if row in ct:
                ct.append(col)
                del unpicked[unpicked.index(col)]
    else: # both picked
        # Connect two circuits
        for c1 in circts:
            if row in c1:
                if col in c1:
                    break  # already connected
                for c2 in circts:
                    if col in c2 and c1 != c2:
                        c1.extend(c2)
                        circts.remove(c2)
                        break
                break
                
    nconects += 1
    # print(row, col, dist[row, col], nconects)
    # print(circts)
    dist[row, col] = np.inf

    max_dt_len = max([len(ct) for ct in circts])

print("Final:", row, col, dist[row, col])
print(bxs[row], bxs[col], unpicked)
print(bxs[row][0] * bxs[col][0])