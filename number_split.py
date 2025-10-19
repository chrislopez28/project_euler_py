from itertools import zip_longest


def number_split(n : int, x : int):
    sn = str(n)

    if len(sn) == 1:
        return [sn]

    binx = bin(x)[2:]
    padx = binx.zfill(len(sn)-1)
    sx = padx.replace('1','#').replace('0','_')

    # print(padx)

    sr = "".join(i + j for i, j in zip_longest(sn, sx, fillvalue='')).replace('_', '')
    sr = sr.split('#')
    
    while '' in sr:
        sr.remove('')
    
    return sr

def sum_slist(l : list):
    if len(l) == 0:
        return 0

    return sum(map(int,l))

x = 14
sx = bin(x)[2:]
sx = sx.replace('1','#').replace('0','_')

n = 52411
sn = str(n)

sr = "".join(i + j for i, j in zip_longest(sn, sx, fillvalue='')).replace('_', '')
splits = sr.split('#')
print(sr)
print(splits)
total = sum(map(int, splits))
print(total)
print(number_split(n,x), sum_slist(number_split(n,x)))
print(number_split(n,1), sum_slist(number_split(n,1)))
print(number_split(n,5), sum_slist(number_split(n,5)))


# for i in range(1,16):
#     print(number_split(9801, i))

s_numbers = []
check = 10

for i in range(2, 1000001):
    square = i**2
    num_digits = len(str(square))

    if square % check == 0:
        print(square)
        check *= 10


    for j in range(2**num_digits):
        if i == sum_slist(number_split(square,j)):
            s_numbers.append(square)
            break

print(s_numbers, sum(s_numbers))
