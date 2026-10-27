n = 123456789012345
a = 5377543210987654321
b = 12345678914335

try:
	a_inv = mod(1/a, n)
	print(f"1/a mod n = {a_inv}")
except:
	print("a no es inversible mod n")

try:
	b_inv = mod(1/b, n)
	print(f"1/b mod n = {b_inv}")
except:
	print("b no es inversible mod n")
