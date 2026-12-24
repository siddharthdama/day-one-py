def greet_customer():
    print("Hello! Welcome to our lemonade stand. ")
    print ("We have a variety of refreshing lemonade flavors to choose from. ")

greet_customer()

price_per_cup = float(input("Enter the price per cup of lemonade in dollars: "))
cups_sold = int(input("Enter the number of cups sold: "))

def calculate_total(price, cups):
    total = price * cups
    return total
total_cost = calculate_total(price_per_cup, cups_sold)

rounded_total = round(total_cost, 2)
print("Total_cost:",rounded_total)

amount_paid = float(input("Enter the amount paid by the customer in dollars: "))

def calculate_change(amount_paid, rounded_total):
    change = amount_paid - rounded_total
    return change

change_due = calculate_change(amount_paid, rounded_total)
rounded_change = round(change_due, 2)

def thank_you_message(cups):
    if cups >= 5:
        return"wow, thank you for buying so many cups of lemonade! We appreciate your support!"
    else:
        return "Thank you for your purchase! We hope you enjoy your lemonade!"
    print("")
    print("========lemonade stand reciept========")
    print("Cups sold:", cups_sold)
    print("Total cost: $", rounded_total)
    print("Amount paid: $", amount_paid)
    print("Change due: $", rounded_change)