x = "1_2_3_4_5_6_7_8_9_0"

square_length = len(x)

n = 1000000000
possibilities = []

result = "Not Found"

while (len(str(n**2)) == 19) and str(n**2)[0] == "1":
    if str(n)[-1] == "0" or str(n)[-1] == "5":
        square = n**2
        s_square = str(square)

        if s_square[0] == x[0] and s_square[2] == x[2] and s_square[4] == x[4] and s_square[6] == x[6] and s_square[8] == x[8] and s_square[10] == x[10] and s_square[12] == x[12] and s_square[14] == x[14] and s_square[16] == x[16] and s_square[18] == x[18]:
            result = str(n)
            break

    n += 1

print("Done. Answer:", result)