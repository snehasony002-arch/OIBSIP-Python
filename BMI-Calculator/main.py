import tkinter as tk
from tkinter import messagebox, Toplevel
import csv
import os


# -------------------- Save Record --------------------
def save_record(name, weight, height, bmi, category):
    file_exists = os.path.isfile("bmi_records.csv")

    with open("bmi_records.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Name", "Weight", "Height", "BMI", "Category"])

        writer.writerow([
            name,
            weight,
            height,
            f"{bmi:.2f}",
            category
        ])


# -------------------- Calculate BMI --------------------
def calculate_bmi():
    try:
        name = name_entry.get().strip()

        if name == "":
            messagebox.showerror("Input Error", "Please enter your name.")
            return

        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror(
                "Input Error",
                "Weight and Height must be greater than zero."
            )
            return

        bmi = weight / (height ** 2)

        result_label.config(text=f"BMI: {bmi:.2f}")

        if bmi < 18.5:
            category = "Underweight"
            color = "blue"

        elif bmi < 25:
            category = "Normal Weight"
            color = "green"

        elif bmi < 30:
            category = "Overweight"
            color = "orange"

        else:
            category = "Obese"
            color = "red"

        category_label.config(
            text=f"Category: {category}",
            fg=color
        )

        # Save record
        save_record(name, weight, height, bmi, category)

        messagebox.showinfo(
            "Success",
            "BMI calculated and saved successfully!"
        )

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numbers for weight and height."
        )


# -------------------- Clear Fields --------------------
def clear_fields():
    name_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)

    result_label.config(text="BMI:")
    category_label.config(text="Category:", fg="black")




def view_history():
    win=Toplevel(root)
    win.title("BMI History")
    win.geometry("700x400")
    txt=tk.Text(win,font=("Consolas",10))
    txt.pack(fill="both",expand=True)
    if not os.path.exists("bmi_records.csv"):
        txt.insert(tk.END,"No records found.")
        return
    with open("bmi_records.csv") as f:
        txt.insert(tk.END,f.read())

# -------------------- Main Window --------------------
root = tk.Tk()

root.title("BMI Calculator")
root.geometry("520x500")
root.resizable(False, False)
root.configure(bg="#EAF4FC")


# -------------------- Title --------------------
title_label = tk.Label(
    root,
    text="BMI Calculator",
    font=("Arial", 22, "bold"),
    bg="#EAF4FC",
    fg="#1F3C88"
)
title_label.pack(pady=15)


# -------------------- Name --------------------
tk.Label(
    root,
    text="Name",
    font=("Arial", 12),
    bg="#EAF4FC"
).pack()

name_entry = tk.Entry(root, width=30)
name_entry.pack(pady=5)


# -------------------- Weight --------------------
tk.Label(
    root,
    text="Weight (kg)",
    font=("Arial", 12),
    bg="#EAF4FC"
).pack()

weight_entry = tk.Entry(root, width=30)
weight_entry.pack(pady=5)


# -------------------- Height --------------------
tk.Label(
    root,
    text="Height (m)",
    font=("Arial", 12),
    bg="#EAF4FC"
).pack()

height_entry = tk.Entry(root, width=30)
height_entry.pack(pady=5)
# -------------------- Buttons --------------------
button_frame=tk.Frame(root,bg="#EAF4FC")
button_frame.pack(pady=10)

calculate_button = tk.Button(
    button_frame,
    text="Calculate BMI",
    font=("Arial", 12, "bold"),
    bg="#1F3C88",
    fg="white",
    command=calculate_bmi
)
calculate_button.grid(row=0,column=0,padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12),
    command=clear_fields
)
clear_button.grid(row=0,column=1,padx=5)

history_button=tk.Button(button_frame,text="History",font=("Arial",12),command=view_history)
history_button.grid(row=0,column=2,padx=5)

exit_button=tk.Button(button_frame,text="Exit",font=("Arial",12),bg="red",fg="white",command=root.destroy)
exit_button.grid(row=0,column=3,padx=5)


# -------------------- Result --------------------
result_label = tk.Label(
    root,
    text="BMI:",
    font=("Arial", 16, "bold"),
    bg="#EAF4FC"
)
result_label.pack(pady=10)


category_label = tk.Label(
    root,
    text="Category:",
    font=("Arial", 16, "bold"),
    bg="#EAF4FC"
)
category_label.pack()


# -------------------- Run Application --------------------
root.mainloop()
