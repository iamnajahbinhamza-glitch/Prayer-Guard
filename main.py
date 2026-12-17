
import tkinter as tk
from tkinter import messagebox

app = tk.Tk()
app.title("Prayer Guard")
app.geometry("400x500")
app.configure(bg="#10251D")

title = tk.Label(
    app,
    text="🕌 PRAYER GUARD",
    font=("Arial", 22, "bold"),
    bg="#10251D",
    fg="white"
)
title.pack(pady=30)

subtitle = tk.Label(
    app,
    text="Offline Prayer Reminder",
    font=("Arial", 12),
    bg="#10251D",
    fg="#B8D8C5"
)
subtitle.pack()

prayers = ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"]
entries = {}

for prayer in prayers:
    frame = tk.Frame(app, bg="#10251D")
    frame.pack(pady=10)

    tk.Label(
        frame,
        text=prayer,
        width=12,
        anchor="w",
        bg="#10251D",
        fg="white",
        font=("Arial", 12)
    ).pack(side="left")

    entry = tk.Entry(frame, width=12, font=("Arial", 12))
    entry.pack(side="left")
    entries[prayer] = entry

def save_times():
    times = {
        prayer: entry.get()
        for prayer, entry in entries.items()
    }

    with open("prayer_times.txt", "w") as file:
        for prayer, time in times.items():
            file.write(f"{prayer}={time}\n")

    messagebox.showinfo(
        "Prayer Guard",
        "Prayer times saved successfully!"
    )

tk.Button(
    app,
    text="SAVE PRAYER TIMES",
    command=save_times,
    bg="#D5B66B",
    fg="black",
    font=("Arial", 12, "bold"),
    padx=20,
    pady=12
).pack(pady=30)

app.mainloop()
