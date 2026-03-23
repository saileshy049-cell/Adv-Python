# Restaurant Menu (item: price)
menu = {
    "Burger": 100,
    "Pizza": 250,
    "Pasta": 150,
    "Coke": 50,
    "Fries": 80
}

order = {}
total = 0

print("------ MENU ------")
for item, price in menu.items():
    print(item, ":", price)

# Ordering loop
while True:
    item = input("\nEnter item to order: ")
    
    if item in menu:
        qty = int(input("Enter quantity: "))
        order[item] = order.get(item, 0) + qty
        total += menu[item] * qty
        print(f"{item} added!")
    else:
        print("Item not available!")
    
    more = input("Do you want to order more? (yes/no): ")
    if more.lower() != "yes":
        break

# Bill calculation
tax = total * 0.05   # 5% tax
final_bill = total + tax

# Display bill
print("\n------ BILL ------")
for item, qty in order.items():
    print(item, "x", qty, "=", menu[item]*qty)

print("Total:", total)
print("Tax (5%):", tax)
print("Final Bill:", final_bill)