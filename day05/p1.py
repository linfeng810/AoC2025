lns = open("input.txt").readlines()
lns = [x.strip() for x in lns]
frs = []
ig = []
for (i, ln) in enumerate(lns):
    if ln == "":
        # print(f"Stopping at line {i}")
        break
    frs.append(ln)
for ln in lns[i + 1 :]:
    ig.append(ln)

frs = [(int(x.split("-")[0]), int(x.split("-")[1])) for x in frs]
ig = [int(x) for x in ig]

ni = 0
for i in ig:
    for (a, b) in frs:
        if a <= i <= b:
            ni += 1
            break
print(ni)