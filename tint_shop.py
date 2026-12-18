import os

DATA_FILE = "tint_jobs.txt"
REPORT_FILE = "tint_report.txt"
FILM_PRICES = {"Dyed": 30.00, "Carbon": 45.00, "Ceramic": 75.00}
SHADES = [5, 20, 35, 50, 70]


def load_jobs():
    jobs = []
    if not os.path.exists(DATA_FILE):
        return jobs

    data_file = open(DATA_FILE, "r")
    for line in data_file:
        line = line.strip()
        if line != "":
            parts = line.split(",")
            job = {
                "customer": parts[0],
                "vehicle": parts[1],
                "film": parts[2],
                "shade": int(parts[3]),
                "windows": int(parts[4]),
                "price": float(parts[5]),
            }
            jobs.append(job)
    data_file.close()
    return jobs


def save_jobs(jobs):
    data_file = open(DATA_FILE, "w")
    for job in jobs:
        data_file.write(f"{job['customer']},{job['vehicle']},{job['film']},"
                        f"{job['shade']},{job['windows']},{job['price']:.2f}\n")
    data_file.close()


def calculate_price(film, windows):
    return FILM_PRICES[film] * windows


def show_menu():
    print()
    print("========== TINT SHOP JOB TRACKER ==========")
    print("  1. Add a job")
    print("  2. View all jobs")
    print("  3. Find a job by customer")
    print("  4. Delete a job")
    print("  5. Save report to file")
    print("  6. Quit")
    print("===========================================")
    choice = input("Choose an option (1-6): ").strip()
    return choice


def get_film_type():
    film = input("Film type (Dyed, Carbon, Ceramic): ").strip().title()
    while film not in FILM_PRICES:
        print("Please enter Dyed, Carbon or Ceramic.")
        film = input("Film type (Dyed, Carbon, Ceramic): ").strip().title()
    return film


def get_shade():
    shade = input("Shade % (5, 20, 35, 50, 70): ").strip()
    while not shade.isdigit() or int(shade) not in SHADES:
        print("Please enter 5, 20, 35, 50 or 70.")
        shade = input("Shade % (5, 20, 35, 50, 70): ").strip()
    return int(shade)


def get_windows():
    windows = input("Number of windows (1-10): ").strip()
    while not windows.isdigit() or int(windows) < 1 or int(windows) > 10:
        print("Please enter a whole number from 1 to 10.")
        windows = input("Number of windows (1-10): ").strip()
    return int(windows)


def add_job(jobs):
    print()
    print("--- Add a Job ---")
    customer = input("Customer last name: ").strip().title()
    while customer == "":
        customer = input("Customer last name: ").strip().title()
    vehicle = input("Vehicle (ex. 2019 Honda Civic): ").strip()
    film = get_film_type()
    shade = get_shade()
    windows = get_windows()

    price = calculate_price(film, windows)

    job = {"customer": customer, "vehicle": vehicle, "film": film,
           "shade": shade, "windows": windows, "price": price}
    jobs.append(job)
    save_jobs(jobs)

    print(f"Job added for {customer}. Price: ${price:,.2f}")


def print_header():
    print(f"{'#':<4}{'Customer':<14}{'Vehicle':<22}{'Film':<9}{'Shade':>6}{'Windows':>9}{'Price':>11}")
    print("-" * 75)


def print_job(number, job):
    print(f"{number:<4}{job['customer']:<14}{job['vehicle']:<22}{job['film']:<9}"
          f"{str(job['shade']) + '%':>6}{job['windows']:>9}{job['price']:>11,.2f}")


def view_jobs(jobs):
    print()
    print("--- All Jobs ---")
    if len(jobs) == 0:
        print("No jobs have been entered yet.")
        return

    total_sales = 0
    print_header()
    for i in range(len(jobs)):
        print_job(i + 1, jobs[i])
        total_sales = total_sales + jobs[i]["price"]
    print("-" * 75)
    print(f"Jobs: {len(jobs)}     Total sales: ${total_sales:,.2f}")


def find_job(jobs):
    print()
    print("--- Find a Job ---")
    search_name = input("Enter customer last name: ").strip().title()

    found = False
    for i in range(len(jobs)):
        if jobs[i]["customer"] == search_name:
            if found == False:
                print_header()
                found = True
            print_job(i + 1, jobs[i])

    if found == False:
        print(f"No job found for customer '{search_name}'.")


def delete_job(jobs):
    view_jobs(jobs)
    if len(jobs) == 0:
        return

    number = input("Enter the job # to delete (or press Enter to cancel): ").strip()
    if number == "":
        print("Delete cancelled.")
        return
    if not number.isdigit() or int(number) < 1 or int(number) > len(jobs):
        print("That job number does not exist.")
        return

    job = jobs[int(number) - 1]
    confirm = input(f"Delete the job for {job['customer']} ({job['vehicle']})? (Y/N): ").strip().upper()
    if confirm == "Y":
        jobs.pop(int(number) - 1)
        save_jobs(jobs)
        print("Job deleted.")
    else:
        print("Delete cancelled.")


def save_report(jobs):
    total_sales = 0
    film_totals = {}
    for film in FILM_PRICES:
        film_totals[film] = 0

    report = open(REPORT_FILE, "w")
    report.write("TINT SHOP JOB REPORT\n")
    report.write("=" * 75 + "\n")
    report.write(f"{'Customer':<14}{'Vehicle':<22}{'Film':<9}{'Shade':>6}{'Windows':>9}{'Price':>11}\n")
    report.write("-" * 75 + "\n")
    for job in jobs:
        report.write(f"{job['customer']:<14}{job['vehicle']:<22}{job['film']:<9}"
                     f"{str(job['shade']) + '%':>6}{job['windows']:>9}{job['price']:>11,.2f}\n")
        total_sales = total_sales + job["price"]
        film_totals[job["film"]] = film_totals[job["film"]] + job["price"]
    report.write("-" * 75 + "\n")
    report.write(f"Number of jobs: {len(jobs)}\n")
    for film in film_totals:
        report.write(f"{film + ' sales:':<16}${film_totals[film]:>10,.2f}\n")
    report.write(f"{'Total sales:':<16}${total_sales:>10,.2f}\n")
    report.close()

    print()
    print(f"Report saved to {REPORT_FILE} ({len(jobs)} jobs, total sales ${total_sales:,.2f}).")


def main():
    jobs = load_jobs()
    print(f"Welcome! {len(jobs)} saved job(s) loaded.")

    choice = show_menu()
    while choice != "6":
        if choice == "1":
            add_job(jobs)
        elif choice == "2":
            view_jobs(jobs)
        elif choice == "3":
            find_job(jobs)
        elif choice == "4":
            delete_job(jobs)
        elif choice == "5":
            save_report(jobs)
        else:
            print("Invalid option. Please choose 1 to 6.")
        choice = show_menu()

    save_jobs(jobs)
    print("Jobs saved. Goodbye!")


if __name__ == "__main__":
    main()
