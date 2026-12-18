purchase_price = float(input("Enter the purchase price per share: "))
current_price = float(input("Enter the current stock price: "))
quantity = int(input("Enter the quantity of stock: "))

value = (current_price - purchase_price) * quantity

print()
print(f"Change in value: ${value:,.2f}")
