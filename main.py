
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from datetime import datetime
import json

DATA_FILE = Path.home() / "PrayerGuardTimes.json"

PRAYERS = ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"]

def load_times():
    try:
        return json.loads(DATA_FILE.read_text())
    except Exception:
        return {
            "Fajr": "05:15",
            "Dhuhr": "12:30",
            "Asr": "15:45",
            "Maghrib": "18:10",
            "Isha": "19:30"
        }

root = tk.Tk()
root.title("Prayer Guard")
root.geometry("440x560")
root.configure(bg="#10251D")

times = load_times()
entries = {}

tk.Label(
    root, text="PRAYER GUARD",
    font=("Arial", 25, "bold"),
    bg="#10251D", fg="white"
).pack(pady=25)

tk.Label(
    root, text="Offline Prayer Reminder",
    font=("Arial", 12),
    bg="#10251D", fg="#B8D8C5"
).pack(pady=5)

for prayer in PRAYERS:
    frame = tk.Frame(root, bg="#10251D")
    frame.pack(pady=9)

    tk.Label(
        frame, text=prayer, width=12,
        font=("Arial", 13),
        bg="#10251D", fg="white"
    ).pack(side="left")

    entry = tk.Entry(frame, width=10, font=("Arial", 13))
    entry.insert(0, times.get(prayer, "00:00"))
    entry.pack(side="left")
    entries[prayer] = entry

def save_times():
    new_times = {}

    try:
        for prayer, entry in entries.items():
            value = entry.get().strip()
            datetime.strptime(value, "%H:%M")
            new_times[prayer] = value

        DATA_FILE.write_text(json.dumps(new_times))
        messagebox.showinfo(
            "Prayer Guard",
            "Prayer times saved!"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid time",
            "Use 24-hour format HH:MM"
        )

def show_reminder(prayer):
    popup = tk.Toplevel(root)
    popup.title("Prayer Time")
    popup.geometry("400x240")
    popup.configure(bg="#10251D")
    popup.attributes("-topmost", True)

    tk.Label(
        popup, text="🕌 Prayer Time!",
        font=("Arial", 22, "bold"),
        bg="#10251D", fg="white"
    ).pack(pady=20)

    tk.Label(
        popup,
        text=f"{prayer} time has arrived.\n"
             "Please pause your work and pray.",
        font=("Arial", 13),
        bg="#10251D", fg="white"
    ).pack(pady=15)

    tk.Button(
        popup, text="Close",
        command=popup.destroy,
        font=("Arial", 12),
        bg="#D5B66B"
    ).pack(pady=10)

fired = set()

def check_prayer_times():
    now = datetime.now()
    current = now.strftime("%H:%M")
    today = now.strftime("%Y-%m-%d")

    for prayer, entry in entries.items():
        key = today + prayer

        if entry.get().strip() == current and key not in fired:
            fired.add(key)
            show_reminder(prayer)

    root.after(1000, check_prayer_times)

tk.Button(
    root, text="SAVE PRAYER TIMES",
    command=save_times,
    font=("Arial", 13, "bold"),
    bg="#D5B66B", fg="black",
    padx=20, pady=12
).pack(pady=30)

root.after(1000, check_prayer_times)
root.mainloop()
