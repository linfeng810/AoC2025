import numpy as np
inp = open("input.txt").read().split("\n")
inp = np.asarray([[c for c in line] for line in inp if line])

B_str = np.zeros_like(inp, dtype=int)  # Beam strength
for r in range(1, inp.shape[0]):
    row_up = inp[r - 1]
    row = inp[r]
    for c in range(inp.shape[1]):
        if row_up[c] == "S":
            row[c] = "|"
            B_str[r-1, c] = 1
            B_str[r, c] = 1
        elif row_up[c] == "|" and row[c] == "^":
            inp[r, c-1] = "|"
            B_str[r, c-1] += B_str[r-1, c]
            inp[r, c+1] = "|"
            B_str[r, c+1] += B_str[r-1, c]
            inp[r, c] = "v"  # Split activated
        elif row_up[c] == "|" and row[c] == ".":
            inp[r, c] = "|"
            B_str[r, c] += B_str[r-1, c]
        elif row_up[c] == "|" and row[c] == "|":
            B_str[r, c] += B_str[r-1, c]
# [print(''.join(row)) for row in inp]
# [print(''.join(map(str, row))) for row in B_str]
print(np.sum(B_str[-1, :]))