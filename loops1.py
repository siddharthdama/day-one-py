print("=====================================")
print("welcome the sum finder")
print("=====================================")

n = int(input("Enter a number whose sum you want to find: "))
sum = 0

for i in range(1, n + 1):
    sum = sum+i
    print("\nsum =", sum)
    