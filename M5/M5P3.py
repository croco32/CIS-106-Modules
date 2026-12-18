num_books = int(input("Enter the number of books to order: "))
cost_per_book = float(input("Enter the cost per book: "))

order_total = num_books * cost_per_book

if order_total > 50.00:
    shipping = 0
else:
    shipping = 25.00

print()
print(f"Order total: ${order_total:,.2f}")
print(f"Shipping charge: ${shipping:,.2f}")
