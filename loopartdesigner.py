
rows = int(input("Rows for Star Pyramid: "))
for i in range(rows):
  print("* " * (i + 1))

rows = int(input("Rows for Floyd's Triangle: "))
num = 1
for i in range(1, rows + 1):
  for j in range(i):
    print(num, end=" ")
    num += 1
  print()

half = int(input("Half-rows for Diamond: "))
for i in range(1, half + 1):  # Upper half
  print(" " * (half - i) + "* " * i)
for i in range(half - 1, 0, -1):  # Lower half
  print(" " * (half - i) + "* " * i)