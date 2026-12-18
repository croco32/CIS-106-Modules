import os
import tkinter as tk
from tkinter import messagebox

PAY_RATES = {"L": 25.00, "A": 30.00, "J": 50.00}
REGULAR_HOURS = 40
RESULTS_FILE = "payroll_results.txt"


def get_pay_rate(job_code):
    if job_code in PAY_RATES:
        return PAY_RATES[job_code]
    return 0


def compute_gross_pay(hours, rate):
    if hours > REGULAR_HOURS:
        return (REGULAR_HOURS * rate) + ((hours - REGULAR_HOURS) * rate * 1.5)
    return hours * rate


def save_result(line):
    file_exists = os.path.exists(RESULTS_FILE)

    results_file = open(RESULTS_FILE, "a")
    if file_exists:
        status = "Result appended to " + RESULTS_FILE
    else:
        status = RESULTS_FILE + " did not exist - file created"
        header = f"{'Last Name':<14}{'Code':^6}{'Hours':>8}{'Rate':>9}{'Gross Pay':>13}\n"
        results_file.write(header)
        results_file.write("-" * 50 + "\n")
    results_file.write(line)
    results_file.close()
    return status


class PayrollWindow:

    def __init__(self, window):
        self.window = window
        self.window.title("Payroll Calculator")
        self.total_gross_pay = 0

        tk.Label(window, text="Last name:").grid(row=0, column=0, sticky="e", padx=5, pady=3)
        self.last_name_entry = tk.Entry(window, width=20)
        self.last_name_entry.grid(row=0, column=1, sticky="w")

        tk.Label(window, text="Job code (L, A or J):").grid(row=1, column=0, sticky="e", padx=5, pady=3)
        self.job_code_entry = tk.Entry(window, width=5)
        self.job_code_entry.grid(row=1, column=1, sticky="w")

        tk.Label(window, text="Hours worked:").grid(row=2, column=0, sticky="e", padx=5, pady=3)
        self.hours_entry = tk.Entry(window, width=8)
        self.hours_entry.grid(row=2, column=1, sticky="w")

        button_frame = tk.Frame(window)
        button_frame.grid(row=3, column=0, columnspan=2, pady=8)
        tk.Button(button_frame, text="Calculate", width=10, command=self.calculate).pack(side="left", padx=4)
        tk.Button(button_frame, text="Clear", width=10, command=self.clear_inputs).pack(side="left", padx=4)
        tk.Button(button_frame, text="Quit", width=10, command=window.destroy).pack(side="left", padx=4)

        self.results_text = tk.Text(window, width=52, height=10, font=("Courier", 12))
        self.results_text.grid(row=4, column=0, columnspan=2, padx=10)
        header = f"{'Last Name':<14}{'Code':^6}{'Hours':>8}{'Rate':>9}{'Gross Pay':>13}\n"
        self.results_text.insert("end", header)
        self.results_text.insert("end", "-" * 50 + "\n")

        self.total_label = tk.Label(window, text="Total gross pay: $0.00", font=("Courier", 12, "bold"))
        self.total_label.grid(row=5, column=0, columnspan=2, pady=4)

        self.status_label = tk.Label(window, text="", fg="blue")
        self.status_label.grid(row=6, column=0, columnspan=2, pady=4)

    def calculate(self):
        last_name = self.last_name_entry.get().strip()
        job_code = self.job_code_entry.get().strip().upper()

        try:
            hours = float(self.hours_entry.get())
        except ValueError:
            messagebox.showerror("Input error", "Hours worked must be a number.")
            return

        if last_name == "" or get_pay_rate(job_code) == 0:
            messagebox.showerror("Input error", "Enter a last name and a job code of L, A or J.")
            return

        rate = get_pay_rate(job_code)
        gross_pay = compute_gross_pay(hours, rate)
        self.total_gross_pay = self.total_gross_pay + gross_pay

        row = f"{last_name:<14}{job_code:^6}{hours:>8.1f}{rate:>9.2f}{gross_pay:>13,.2f}\n"
        self.results_text.insert("end", row)
        self.status_label.config(text=save_result(row))
        self.total_label.config(text=f"Total gross pay: ${self.total_gross_pay:,.2f}")
        self.clear_inputs()

    def clear_inputs(self):
        self.last_name_entry.delete(0, "end")
        self.job_code_entry.delete(0, "end")
        self.hours_entry.delete(0, "end")
        self.last_name_entry.focus()


def main():
    window = tk.Tk()
    PayrollWindow(window)
    window.mainloop()


if __name__ == "__main__":
    main()
