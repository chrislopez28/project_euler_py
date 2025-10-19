import math

def reduce(n, d):
    n1 = n
    d1 = d
    divisor = math.gcd(n1, d1)

    while divisor != 1:
        n1 = n1 / divisor
        d1 = d1 / divisor

        divisor = math.gcd(int(n1), int(d1))

    return (int(n1), int(d1))

print(reduce(5000, 12000))

# n1/d = 1/2; n2/d = 1/3
n1 = 12000 / 3
n2 = 12000 / 2

# print(n1, n2)

fracs = {}

for d in range(4, 8 + 1):
    n1 = math.ceil(d / 3)
    n2 = math.floor(d / 2)
    print(n1, n2)

    for j in range(n1 + 1, n2):
        frac_tuple = reduce(j, d)
        if frac_tuple not in fracs:
            fracs[frac_tuple] = True

print(len(fracs))
print(fracs)
