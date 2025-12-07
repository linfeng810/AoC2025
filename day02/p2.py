with open("input.txt") as f:
    ln = f.readline().strip()
rgs = [rg.split("-") for rg in ln.split(",")]
rgs = [(int(rg[0]), int(rg[1])) for rg in rgs]

def split_into_n_parts(s, len_part):
    return [s[i:i+len_part] for i in range(0, len(s), len_part)]

sum = 0
for rg1, rg2 in rgs:
    for n in range(rg1, rg2 + 1):
        ns = str(n)
        for rpt_len in range(1, len(ns) // 2 + 1):
            if len(ns) % rpt_len != 0:
                continue
            parts = split_into_n_parts(ns, rpt_len)
            # print(parts)
            if all(p == parts[0] for p in parts):
                sum += n
                break
print(sum)