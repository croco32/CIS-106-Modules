def student_averages(grades):
    averages = []
    for name in grades:
        avg = (grades[name][0] + grades[name][1] + grades[name][2]) / 3
        averages.append([name, avg])
    return averages


def class_grade_averages(grades):
    totals = [0, 0, 0]
    for name in grades:
        for i in range(3):
            totals[i] = totals[i] + grades[name][i]

    class_avgs = []
    for i in range(3):
        class_avgs.append(totals[i] / len(grades))
    return class_avgs


def main():
    grades = {
        "Adams": [88, 92, 79],
        "Baker": [92, 85, 90],
        "Clark": [75, 80, 72],
        "Davis": [81, 77, 89],
        "Evans": [95, 98, 93],
    }

    averages = student_averages(grades)
    class_avgs = class_grade_averages(grades)

    print(f"{'Student':<10}{'Grade 1':>9}{'Grade 2':>9}{'Grade 3':>9}{'Average':>10}")
    print("-" * 47)

    for student in averages:
        name = student[0]
        g = grades[name]
        print(f"{name:<10}{g[0]:>9}{g[1]:>9}{g[2]:>9}{student[1]:>10.2f}")

    print("-" * 47)
    print(f"{'Class avg':<10}{class_avgs[0]:>9.2f}{class_avgs[1]:>9.2f}{class_avgs[2]:>9.2f}")


main()
