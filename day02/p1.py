with open("input.txt") as f:
    ln = f.readline().strip()
rgs = [rg.split("-") for rg in ln.split(",")]
rgs = [(int(rg[0]), int(rg[1])) for rg in rgs]

sum = 0
for rg1, rg2 in rgs:
    for n in range(rg1, rg2 + 1):
        ns = str(n)
        if len(ns) % 2 != 0:
            continue
        mid = len(ns) // 2
        left = ns[:mid]
        right = ns[mid:]
        # print(left, right)
        if left == right:
            sum += n
print(sum)