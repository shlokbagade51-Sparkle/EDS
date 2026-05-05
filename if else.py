n=int(input())
if n<10:
	print(n*n)
elif 9<n<100:
	print(f"{n**(1/2):.2F}")

elif 99<n<1000:
	print(F"{n**(1/3):.2f}")
else:
	print("Invalid")