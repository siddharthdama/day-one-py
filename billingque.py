low = med = high = customers = total_sales = 0
billing = True

while billing:
    name = input("Customer name: ")
    item_count = int(input("How many items? "))

    # Part 3: continue on bad item count
    if item_count <= 0:
        print("Enter a positive number.")
        continue

    customer_total = 0
    item_num = 1

    while item_num <= item_count:
        item_name = input("Item name: ")
        price = int(input("Price: "))
        qty = int(input("Quantity: "))

        if price <= 0 or qty <= 0:
            print("Enter positive values.")
            continue

        item_total = price * qty
        print(f"{item_name}: {qty} x {price} = {item_total}")
        customer_total += item_total

        if price < 50:
            low += qty
        elif price <= 100:
            med += qty
        else:
            high += qty
        item_num += 1

    customers += 1
    total_sales += customer_total
    print(f"Total for {name}: {customer_total}")

    if input("Next customer? (yes/no): ") != "yes":
        billing = False

bands = [("Low", low), ("Medium", med), ("High", high)]
print("\n=== Report ===")
for i in range(3):
    label, count = bands[i]
    if count > 0:
        print(f"{label}: {count} ", end="")
        for _ in range(count):
            print("*", end="")
        print()

print(f"Customers: {customers}, Sales: {total_sales}")