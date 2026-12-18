principal = float(input("Enter principal amount: "))
rate = float(input("Enter interest rate: "))

total_interest = 0

print()
print(f"{'Year':<6}{'Beginning':>14}{'Ending':>14}")
print(f"{'':<6}{'Balance':>14}{'Balance':>14}")

for year in range(1, 6):
    beginning = principal
    interest = beginning * rate
    ending = beginning + interest
    total_interest = total_interest + interest

    print(f"{year:<6}{'$' + format(beginning, ',.2f'):>14}{'$' + format(ending, ',.2f'):>14}")

    principal = ending

print()
print(f"Total interest earned: ${total_interest:,.2f}")
