import numpy as np
inp = open("input.txt").read().split("\n")
inp = np.asarray([[c for c in line] for line in inp if line])

for r in range(1, inp.shape[0]):
    row_up = inp[r - 1]
    row = inp[r]
    for c in range(inp.shape[1]):
        if row_up[c] == "S":
            row[c] = "|"
        elif row_up[c] == "|" and row[c] == "^":
            inp[r, c-1] = "|"
            inp[r, c+1] = "|"
            inp[r, c] = "v"  # Split activated
        elif row_up[c] == "|" and row[c] == ".":
            inp[r, c] = "|"
print(np.sum(inp == "v"))