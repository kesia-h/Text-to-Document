from docxtpl import DocxTemplate
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import json
import os

# --- Load or create statistics file ---
def load_stats():
    if not os.path.exists("stats.json"):
        return {"educational": 0, "health": 0}
    with open("stats.json", "r") as f:
        return json.load(f)

def save_stats(stats):
    with open("stats.json", "w") as f:
        json.dump(stats, f, indent=4)

stats = load_stats()

# --- Function to update statistics labels ---
def update_stats_labels():
    educational_count_label.config(text=f"Educational Requests: {stats['educational']}")
    health_count_label.config(text=f"Health Requests: {stats['health']}")

# --- Function to save data to Word ---
def save_to_document():
    name = entry_name.get().strip()
    status = entry_status.get().strip()
    purpose = entry_purpose.get().strip()
    date_value = date_entry.get().strip()

    if not all([name, status, purpose, date_value]):
        messagebox.showwarning("Missing Data", "Please fill out all fields before saving.")
        return

    # --- Update stats based on purpose selected ---
    if purpose.lower() == "educational assistance":
        stats["educational"] += 1
    elif purpose.lower() == "health assistance":
        stats["health"] += 1

    save_stats(stats)
    update_stats_labels()

    # Load the template
    doc = DocxTemplate('template.docx')

    # Context for filling in the template
    context = {
        'name': name,
        'status': status,
        'purpose': purpose,
        'date': date_value
    }

    # Render the template with the context
    doc.render(context)

    # Save a new document
    filename = f"Barangay_Indigency.docx"
    doc.save(filename)

    messagebox.showinfo("Success", f"Document saved as '{filename}'")

# --- Main Window ---
root = tk.Tk()
root.title("Text To Document")
root.geometry("430x520")
root.config(bg="white")

# --- Title ---
title_label = tk.Label(root, text="Text To Document", font=("Arial", 18, "bold"), bg="white")
title_label.pack(pady=20)

# --- Form Fields ---
frame = tk.Frame(root, bg="white")
frame.pack(pady=10)

# Name
tk.Label(frame, text="NAME", font=("Arial", 10, "bold"), bg="white").grid(row=0, column=0, sticky="w", pady=5)
entry_name = tk.Entry(frame, width=40, font=("Arial", 10))
entry_name.grid(row=1, column=0, pady=5)

# Status
tk.Label(frame, text="STATUS", font=("Arial", 10, "bold"), bg="white").grid(row=2, column=0, sticky="w", pady=5)
entry_status = tk.Entry(frame, width=40, font=("Arial", 10))
entry_status.grid(row=3, column=0, pady=5)

# Purpose (Dropdown)
tk.Label(frame, text="PURPOSE", font=("Arial", 10, "bold"), bg="white").grid(row=4, column=0, sticky="w", pady=5)

entry_purpose = ttk.Combobox(frame, width=38, font=("Arial", 10), state="readonly")
entry_purpose['values'] = ["Educational Assistance", "Health Assistance", "Others"]
entry_purpose.grid(row=5, column=0, pady=5)

# Date
tk.Label(frame, text="DATE (YYYY-MM-DD)", font=("Arial", 10, "bold"), bg="white").grid(row=6, column=0, sticky="w", pady=5)
date_entry = tk.Entry(frame, width=40, font=("Arial", 10))
date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
date_entry.grid(row=7, column=0, pady=5)

# --- Statistics Section ---
stats_frame = tk.Frame(root, bg="white")
stats_frame.pack(pady=10)

tk.Label(stats_frame, text="REQUEST STATISTICS", font=("Arial", 12, "bold"), bg="white").pack()

educational_count_label = tk.Label(stats_frame, text="", font=("Arial", 10), bg="white")
educational_count_label.pack()

health_count_label = tk.Label(stats_frame, text="", font=("Arial", 10), bg="white")
health_count_label.pack()

update_stats_labels()  # Display initial stats

# --- Save Button ---
save_button = tk.Button(root, text="Save to Document", font=("Arial", 10, "bold"), bg="black", fg="white",
                        width=20, height=2, command=save_to_document)
save_button.pack(pady=20)

root.mainloop()