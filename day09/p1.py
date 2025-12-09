inp = open("input.txt").read().strip().split("\n")
nums = [(int(x.split(',')[0]), int(x.split(',')[1])) for x in inp]

a_max = 0
for i in range(len(nums)):
    x1, y1 = nums[i]
    for j in range(i + 1, len(nums)):
        x2, y2 = nums[j]
        a_max = max(a_max, (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1))
print(a_max)