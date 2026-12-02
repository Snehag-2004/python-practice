
l = [0, 1, 0, 2, 0, 3]

nonzero = [x for x in l if x != 0]

zeros = [x for x in l if x == 0]

result = nonzero + zeros

print(result)
