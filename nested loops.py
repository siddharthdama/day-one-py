print ("=============atm cash dispenser==================\n")
total_100 = total_50 = total_20 = total_10 = total_5 = total_1 = 0
customers_served = 0
total_dispensed = 0

serving = True
while serving:
    name = input(f"Enter customer name: ")
    amount = int(input(f"Hello {name}! please enter the withdrawal amount: "))
    if amount <= 0:
        print("Invalid amount. Please enter a positive value.")
        continue

    print(f"\nDispensing {amount} units for {name}:)")
    remaining = amount
    idx = 1
    while idx <= 6:
        if idx == 1: value = 100
        elif idx == 2: value = 50
        elif idx == 3: value = 20
        
        elif idx == 4: value = 10
        elif idx == 5: value = 5
        elif idx == 6: value = 1
        else: value = 1
        
   
    count = remaining// value
    if count > 0:
        print(f"{count} x {value}-unit note(s) = {count * value}")
        if value == 100: total_100 += count
        elif value == 50: total_50 += count
        elif value == 20: total_20 += count
        elif value == 10: total_10 += count
        elif value == 5: total_5 += count
        elif value == 1: total_1 += count
        else: total_1 += count
    idx += 1

customers_served += 1
total_dispensed += amount
print(f"\nTotal amount dispensed: {total_dispensed}")
print(f"Total customers served: {customers_served}")
again = input("next customer? (yes/no): " )
if again != "yes":
    serving = False
    

print ("\n=============daily denomination report==================\n")
for slot in range(1,7):
    if slot == 1: value, total = 100, total_100
    elif slot == 2: value, total = 50, total_50
    elif slot == 3: value, total = 20, total_20
    elif slot == 4: value, total = 10, total_10
    elif slot == 5: value, total = 5, total_5
    elif slot == 6: value, total = 1, total_1
else: value, total = 1, total_1
if total > 0:
    print(f"{total} x {value}-unit note(s) = {total * value}")
