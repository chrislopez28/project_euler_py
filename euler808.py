import math

def is_prime(n):
    """Returns true if n is a prime number"""
    if n <= 1:
        return False
    
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def is_palindrome(n):
    """Returns true if n is a palindrome"""

    sn = str(n)
    sn_rev = sn[::-1]

    if sn == sn_rev:
        return True
    
    return False

def get_primes(n):
    """Returns a list of all primes less than n"""
    return [i for i in range(2, n) if is_prime(i)]

prime_list = get_primes(50000000)
print("Done with list")

reversible_prime_squares = []

for prime in prime_list:
    square = prime**2
    
    if is_palindrome(square):
        continue
    
    ssquare = str(square)
    reversed = ssquare[::-1]

    root = math.isqrt(int(reversed))
    if root*root != int(reversed):
        continue

    if is_prime(root):
        reversible_prime_squares.append(square)
        if len(reversible_prime_squares) >= 50:
            break

print(len(reversible_prime_squares))
print(reversible_prime_squares)
print(sum(reversible_prime_squares[:50]))