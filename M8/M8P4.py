total_extended = 0
count = 0

order_file = open("orders.txt", "r")

item = order_file.readline()

print(f"{'Item':<12}{'Quantity':>10}{'Price':>10}{'Extended':>12}")

while item != "":
    item = item.rstrip("\n")
    quantity = int(order_file.readline())
    price = float(order_file.readline())

    extended_price = quantity * price
    total_extended = total_extended + extended_price
    count = count + 1

    print(f"{item:<12}{quantity:>10}{price:>10,.2f}{extended_price:>12,.2f}")

    item = order_file.readline()

order_file.close()

average = total_extended / count

print()
print(f"Sum of extended prices: ${total_extended:,.2f}")
print("Number of orders:", count)
print(f"Average order: ${average:,.2f}")
