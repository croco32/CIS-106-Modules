def next_month_forecast(month, sales):
    month = month[:3].title()

    if month == "Jan" or month == "Feb" or month == "Mar":
        forecast_percent = 0.10
    elif month == "Apr" or month == "May" or month == "Jun":
        forecast_percent = 0.15
    elif month == "Jul" or month == "Aug" or month == "Sep":
        forecast_percent = 0.20
    else:
        forecast_percent = 0.25

    next_sales = sales * (1 + forecast_percent)
    return next_sales


def main():
    answer = input("Do you want to do the program? (Yes or No): ")

    while answer.lower() == "yes":
        last_name = input("Enter last name: ")
        month = input("Enter the month (ex. Jan): ")
        sales = float(input("Enter sales: "))

        forecast = next_month_forecast(month, sales)

        print("Last name:", last_name)
        print(f"Next month's sales forecast: ${forecast:,.2f}")
        print()

        answer = input("Do you want to do the program again? (Yes or No): ")


main()
