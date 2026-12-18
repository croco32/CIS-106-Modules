principle = float(input("Enter the principle amount of the CD: "))
years = int(input("Enter the years to maturity: "))

if principle > 100000 and years == 5:
    rate = 0.06
elif principle >= 50000 and principle <= 100000 and years == 10:
    rate = 0.05
elif principle >= 50000 and principle <= 100000 and years == 5:
    rate = 0.04
else:
    rate = 0.02

interest = principle * rate

print()
print(f"{'Principle:':<22}{principle:>14,.2f}")
print(f"{'Interest rate:':<22}{rate:>14.2f}")
print(f"{'First year interest:':<22}{interest:>14,.2f}")
