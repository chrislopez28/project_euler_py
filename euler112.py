def is_increasing_number(n):
    sn = str(n)
    last = sn[0]
    result = True

    for i in range(len(sn)):
        if last > sn[i]:
            result = False
            break
        last = sn[i]

    return result

def is_decreasing_number(n):
    sn = str(n)
    last = sn[0]
    result = True

    for i in range(len(sn)):
        if last < sn[i]:
            result = False
            break
        last = sn[i]

    return result
  
def is_bouncy_number(n):
    return not (is_increasing_number(n) or is_decreasing_number(n))

print("134468 is an increasing number?", is_increasing_number(134468))
print("66420 is a decreasing number?", is_decreasing_number(66420))
print("155349 is a bouncy number?", is_bouncy_number(155349))

print(is_bouncy_number(1), is_increasing_number(0), is_decreasing_number(0))

bouncy_count = 0
n = 21780

for i in range(n + 1):
    if is_bouncy_number(i):
        bouncy_count += 1

print(bouncy_count/n)
print(bouncy_count)

bouncy_count = 0
bouncy_proportion = 0
n = 1

while bouncy_proportion <= 0.99:
    if is_bouncy_number(n):
        bouncy_count += 1
    bouncy_proportion = bouncy_count/n
    print(n, bouncy_count, bouncy_proportion)
    if bouncy_proportion == 0.99:
        break
    n += 1

print(n)