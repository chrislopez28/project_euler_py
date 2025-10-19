### Euler 097

# Source: https://en.wikipedia.org/wiki/Power_of_two#:~:text=854775808-,Last%20digits,group%20of%20integers%20modulo%20n).
# The period of the cycle of the last k digits of the powers of 2 is given by: 4 * 5**(k-1)

import sys

sys.set_int_max_str_digits(100000)

cycle = 4*(5**9)
remainder = 7830457 % cycle

last_ten_digits_pow2 = int(str(2**remainder)[-10:])
last_ten_digits = int(str((28433 * last_ten_digits_pow2 + 1))[-10:])

print(last_ten_digits)