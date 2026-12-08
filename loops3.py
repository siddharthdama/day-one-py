print("=====================================")
print("    Welcome to range printer      ")
print("=====================================")

n = int(input("enter the value of n:"))
print ("numbers from {0} to {1} are:".format(1, n))

for i in range(n,0,-1):
    print(i)