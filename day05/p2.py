lns = open("input.txt").readlines()
lns = [x.strip() for x in lns]
frs = []

for (i, ln) in enumerate(lns):
    if ln == "":
        # print(f"Stopping at line {i}")
        break
    frs.append(ln)

frs = [(int(x.split("-")[0]), int(x.split("-")[1])) for x in frs]

frs.sort()
print(frs)
for i in range(len(frs)):
    (a, b) = frs[i]
    for j in range(i + 1, len(frs)):
        (c, d) = frs[j]
        if b < c:
            pass
        elif c <= b < d:
            frs[j] = (b + 1, d)
        elif b >= d:
            frs[j] = (-1, -1)
# print(frs)
ni = 0
for (a, b) in frs:
    if a != -1:
        ni += b - a + 1

print(ni)