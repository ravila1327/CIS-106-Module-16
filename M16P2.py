import tkinter as tk
from tkinter import messagebox


# Saves results to a text file
def save_results(result):
    with open("employee_bonus.txt", "a") as file:
        file.write(result + "\n\n")


# Calculates, displays, and saves the employee bonus
def calculate_bonus():
    try:
        name = name_entry.get()
        salary = float(salary_entry.get())
        rate = float(rate_entry.get())

        bonus = salary * (rate / 100)
        total = salary + bonus

        result = (
            f"Employee: {name}\n"
            f"Salary: ${salary:,.2f}\n"
            f"Bonus: ${bonus:,.2f}\n"
            f"Total Pay: ${total:,.2f}"
        )

        result_label.config(text=result)

        save_results(result)

        messagebox.showinfo("Saved", "Results saved to file.")

    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers.")

    except OSError:
        messagebox.showerror("Error", "Unable to save file.")


# Creates the graphical user interface
def main():
    global name_entry, salary_entry
    global rate_entry, result_label

    window = tk.Tk()
    window.title("Employee Bonus Calculator")
    window.geometry("400x350")

    tk.Label(window, text="Employee Name").pack()
    name_entry = tk.Entry(window)
    name_entry.pack()

    tk.Label(window, text="Annual Salary").pack()
    salary_entry = tk.Entry(window)
    salary_entry.pack()

    tk.Label(window, text="Bonus Percentage").pack()
    rate_entry = tk.Entry(window)
    rate_entry.pack()

    tk.Button(window, text="Calculate Bonus",
              command=calculate_bonus).pack(pady=10)

    result_label = tk.Label(window, text="", justify="left")
    result_label.pack()

    window.mainloop()


# Starts the program
main()
