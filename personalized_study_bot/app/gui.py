import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox
from app.logic import generate_study_plan


def run_app():
    root = tk.Tk()
    root.title("Personalized Study & Productivity Planner Bot")
    root.geometry("650x650")
    root.resizable(False, False)

    # ---------------- COLORS ----------------
    DEFAULT_BG = "#f4f6f7"
    root.configure(bg=DEFAULT_BG)

    # ---------------- HEADER ----------------
    header = tk.Frame(root, bg="#2c3e50", height=80)
    header.pack(fill="x")

    tk.Label(
        header,
        text="🎓 Personalized Study & Productivity Planner",
        bg="#2c3e50",
        fg="white",
        font=("Segoe UI", 16, "bold")
    ).pack(pady=(12, 2))

    tk.Label(
        header,
        text="Plan smart • Study better • Stay consistent",
        bg="#2c3e50",
        fg="#dcdde1",
        font=("Segoe UI", 10)
    ).pack()

    # ---------------- MAIN CARD ----------------
    card = tk.Frame(root, bg="white", bd=1, relief="solid")
    card.pack(padx=20, pady=15, fill="both", expand=True)

    # ---------------- INPUT SECTION ----------------
    input_frame = tk.LabelFrame(
        card,
        text="📥 Study Inputs",
        bg="white",
        font=("Segoe UI", 10, "bold")
    )
    input_frame.pack(fill="x", padx=15, pady=10)

    tk.Label(
        input_frame,
        text="Subjects & Priority (Math:High, Physics:Medium)",
        bg="white"
    ).pack(anchor="w", padx=10, pady=(8, 0))

    subjects_entry = tk.Entry(input_frame, width=60)
    subjects_entry.pack(padx=10, pady=5)

    tk.Label(
        input_frame,
        text="⏱ Available Study Time (hours)",
        bg="white"
    ).pack(anchor="w", padx=10, pady=(8, 0))

    time_entry = tk.Entry(input_frame, width=30)
    time_entry.pack(padx=10, pady=5)

    tk.Label(
        input_frame,
        text="🔋 Energy Level",
        bg="white"
    ).pack(anchor="w", padx=10, pady=(8, 0))

    energy_var = tk.StringVar(value="Medium")
    ttk.Combobox(
        input_frame,
        textvariable=energy_var,
        values=["Low", "Medium", "High"],
        state="readonly",
        width=27
    ).pack(padx=10, pady=5)

    tk.Label(
        input_frame,
        text="🧠 Mood",
        bg="white"
    ).pack(anchor="w", padx=10, pady=(8, 0))

    mood_var = tk.StringVar(value="Relaxed")
    ttk.Combobox(
        input_frame,
        textvariable=mood_var,
        values=["Relaxed", "Stressed"],
        state="readonly",
        width=27
    ).pack(padx=10, pady=5)

    # ---------------- OUTPUT SECTION ----------------
    output_frame = tk.LabelFrame(
        card,
        text="📊 Study Plan Output",
        bg="white",
        font=("Segoe UI", 10, "bold")
    )
    output_frame.pack(fill="both", expand=True, padx=15, pady=10)

    output_text = tk.Text(
        output_frame,
        height=10,
        wrap="word",
        font=("Consolas", 10),
        state="disabled"
    )
    output_text.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)

    scrollbar = tk.Scrollbar(output_frame, command=output_text.yview)
    scrollbar.pack(side="right", fill="y", pady=10)
    output_text.config(yscrollcommand=scrollbar.set)

    # ---------------- STATUS BAR ----------------
    status_var = tk.StringVar(value="Status: Ready")
    status_bar = tk.Label(
        root,
        textvariable=status_var,
        anchor="w",
        bg="#ecf0f1",
        padx=10
    )
    status_bar.pack(fill="x", side="bottom")

    # ---------------- FUNCTIONS ----------------
    def update_theme(energy, mood):
        if energy == "High" and mood == "Relaxed":
            bg = "#d4edda"
        elif energy == "Medium":
            bg = "#d1ecf1"
        else:
            bg = "#fff3cd"

        card.configure(bg=bg)
        input_frame.configure(bg=bg)
        output_frame.configure(bg=bg)

        for widget in input_frame.winfo_children() + output_frame.winfo_children():
            if isinstance(widget, tk.Label):
                widget.configure(bg=bg)

    def on_submit():
        plan = generate_study_plan(
            subjects_entry.get(),
            time_entry.get(),
            energy_var.get(),
            mood_var.get()
        )

        output_text.config(state="normal")
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, plan)
        output_text.config(state="disabled")

        update_theme(energy_var.get(), mood_var.get())
        save_btn.config(state="normal")
        break_btn.config(state="normal")
        status_var.set("Status: Study plan generated")

    def start_break():
        messagebox.showinfo("Break Started", "☕ Take a 5-minute break!")
        status_var.set("Status: Break running")

    def save_plan():
        content = output_text.get("1.0", tk.END).strip()
        if not content:
            return

        os.makedirs("plans", exist_ok=True)
        filename = f"plans/study_plan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

        with open(filename, "w") as f:
            f.write(content)

        messagebox.showinfo("Saved", "💾 Study plan saved successfully")
        status_var.set("Status: Plan saved")

    # ---------------- BUTTONS ----------------
    button_frame = tk.Frame(card, bg="white")
    button_frame.pack(pady=10)

    def hover(btn, color):
        btn.bind("<Enter>", lambda e: btn.config(bg=color))
        btn.bind("<Leave>", lambda e: btn.config(bg="#2c3e50"))

    gen_btn = tk.Button(
        button_frame,
        text="▶ Generate Plan",
        bg="#2c3e50",
        fg="white",
        width=18,
        command=on_submit
    )
    gen_btn.grid(row=0, column=0, padx=5)
    hover(gen_btn, "#34495e")

    break_btn = tk.Button(
        button_frame,
        text="☕ Start Break",
        bg="#2c3e50",
        fg="white",
        width=18,
        state="disabled",
        command=start_break
    )
    break_btn.grid(row=0, column=1, padx=5)
    hover(break_btn, "#34495e")

    save_btn = tk.Button(
        button_frame,
        text="💾 Save Plan",
        bg="#2c3e50",
        fg="white",
        width=18,
        state="disabled",
        command=save_plan
    )
    save_btn.grid(row=0, column=2, padx=5)
    hover(save_btn, "#34495e")

    root.mainloop()
