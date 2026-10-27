n = 123456789012345
a = 5377543210987654321
b = 12345678914335

suma = mod(a+b, n)
mult = mod(a*b, n)
power = power_mod(a, b, n)

print(f"a + b mod n = {suma}")
print(f"a * b mod n = {mult}")
print(f"a ** b mod n = {power}")

