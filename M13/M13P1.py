grades = {
    "Adams": 88,
    "Baker": 92,
    "Clark": 75,
    "Davis": 81,
    "Evans": 95,
}

total = 0

print(f"{'Student':<12}{'Grade':>8}")
print("-" * 20)

for name in grades:
    print(f"{name:<12}{grades[name]:>8}")
    total = total + grades[name]

average = total / len(grades)

print("-" * 20)
print(f"{'Class avg':<12}{average:>8.2f}")
