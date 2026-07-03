import tkinter as tk
from tkinter import messagebox
import requests

API_KEY = "91ce5ebccd2a94c0d0088f73e4154629"


# ---------------- Get Weather ----------------
def get_weather():
    city = city_entry.get().strip()

    if city == "":
        messagebox.showerror("Error", "Please enter a city name.")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        # Print API response for debugging
        

        if response.status_code != 200:
            messagebox.showerror(
                "API Error",
                data.get("message", "Unknown error")
            )
            return

        city_name = data["name"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        description = data["weather"][0]["description"].title()

        result_label.config(
            text=(
                f"City: {city_name}\n\n"
                f"Temperature: {temperature} °C\n"
                f"Feels Like: {feels_like} °C\n"
                f"Humidity: {humidity}%\n"
                f"Wind Speed: {wind_speed} m/s\n"
                f"Weather: {description}"
            )
        )

    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error", f"Network Error:\n{e}")

    except Exception as e:
        messagebox.showerror("Error", f"Unexpected Error:\n{e}")


# ---------------- Clear ----------------
def clear_fields():
    city_entry.delete(0, tk.END)
    result_label.config(text="")


# ---------------- Main Window ----------------
root = tk.Tk()
root.title("Weather App")
root.geometry("520x500")
root.resizable(False, False)
root.configure(bg="#EAF4FC")


# ---------------- Title ----------------
title = tk.Label(
    root,
    text="Weather App",
    font=("Arial", 22, "bold"),
    bg="#EAF4FC",
    fg="#1F3C88"
)
title.pack(pady=20)


# ---------------- City ----------------
city_label = tk.Label(
    root,
    text="Enter City Name",
    font=("Arial", 12),
    bg="#EAF4FC"
)
city_label.pack()

city_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 12),
    justify="center"
)
city_entry.pack(pady=10)


# ---------------- Buttons ----------------
button_frame = tk.Frame(root, bg="#EAF4FC")
button_frame.pack(pady=10)

search_button = tk.Button(
    button_frame,
    text="Search",
    width=10,
    bg="#1F3C88",
    fg="white",
    font=("Arial", 11, "bold"),
    command=get_weather
)
search_button.grid(row=0, column=0, padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    width=10,
    font=("Arial", 11),
    command=clear_fields
)
clear_button.grid(row=0, column=1, padx=5)

exit_button = tk.Button(
    button_frame,
    text="Exit",
    width=10,
    font=("Arial", 11),
    bg="red",
    fg="white",
    command=root.destroy
)
exit_button.grid(row=0, column=2, padx=5)


# ---------------- Result ----------------
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 13),
    bg="#EAF4FC",
    justify="left"
)
result_label.pack(pady=20)


# ---------------- Run ----------------
root.mainloop()
