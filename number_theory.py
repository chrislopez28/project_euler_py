def gcd(a : int, b : int) -> int:
    a1 = a
    b1 = b
    r = a1 % b1 

    while (r > 0):
        a1 = b1
        b1 = r
        r = a1 % b1

    return b1

def lcm(a : int, b : int) -> int:
    return a * b // gcd(a, b)

x = 27
y = 81

print(gcd(x,y))
print(lcm(x,y))