import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

grade_map = {
    "A+": 4.0, "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0, "B-": 2.7,
    "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D+": 1.3, "D": 1.0, "F": 0.0
}

class GPACalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GPA Calculator - By ENG/ Abdallah Farid")
        self.root.geometry("700x700")
        self.root.configure(bg="#f5f5f5")
        self.subject_entries = []
        self.build_gui()

    def build_gui(self):
        try:
            img = Image.open("E:/GPA/GPAproj/logo.png")
            img = img.resize((150, 150))
            self.logo_img = ImageTk.PhotoImage(img)
            logo_label = tk.Label(self.root, image=self.logo_img, bg="#f5f5f5")
            logo_label.pack(pady=10)
        except:
            tk.Label(self.root, text="[Logo Here]", font=("Arial", 12), bg="#f5f5f5").pack(pady=10)

        tk.Label(self.root, text="GPA Calculator", font=("Arial", 20, "bold"), bg="#f5f5f5", fg="#003366").pack()

        options_frame = ttk.Frame(self.root)
        options_frame.pack(pady=20)

        self.old_gpa_option = tk.StringVar(value="no")
        ttk.Label(options_frame, text="Do you have an cumulative GPA?").grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(options_frame, text="Yes", variable=self.old_gpa_option, value="yes", command=self.toggle_old_gpa).grid(row=0, column=1)
        ttk.Radiobutton(options_frame, text="No", variable=self.old_gpa_option, value="no", command=self.toggle_old_gpa).grid(row=0, column=2)

        self.old_gpa_frame = ttk.Frame(options_frame)
        ttk.Label(self.old_gpa_frame, text="Cumulative GPA:").grid(row=0, column=0)
        self.old_gpa_entry = ttk.Entry(self.old_gpa_frame)
        self.old_gpa_entry.grid(row=0, column=1, padx=5)
        ttk.Label(self.old_gpa_frame, text="Cumulative Hours:").grid(row=0, column=2)
        self.old_hours_entry = ttk.Entry(self.old_gpa_frame)
        self.old_hours_entry.grid(row=0, column=3, padx=5)

        subjects_input_frame = ttk.Frame(self.root)
        subjects_input_frame.pack()

        ttk.Label(subjects_input_frame, text="Number of subjects:").grid(row=0, column=0)
        self.subject_count_var = tk.IntVar()
        ttk.Entry(subjects_input_frame, textvariable=self.subject_count_var, width=5).grid(row=0, column=1, padx=5)
        ttk.Button(subjects_input_frame, text="Confirm", command=self.generate_subject_inputs).grid(row=0, column=2)

        canvas_frame = tk.Frame(self.root)
        canvas_frame.pack(expand=True, fill='both', pady=10)

        self.canvas = tk.Canvas(canvas_frame, bg="#f5f5f5", highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_subjects_frame = ttk.Frame(self.canvas)

        self.scrollable_window = self.canvas.create_window((0, 0), window=self.scrollable_subjects_frame, anchor="n")

        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.scrollable_subjects_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.bind("<Configure>", self.resize_scroll_window)

        ttk.Button(self.root, text="Calculate GPA", command=self.calculate_gpa).pack(pady=10)

        self.result_label = tk.Label(self.root, text="", font=("Arial", 14, "bold"), fg="#006600", bg="#f5f5f5")
        self.result_label.pack()

        tk.Label(self.root, text="By ENG/ Abdallah Farid", fg="gray", bg="#f5f5f5").pack(side="bottom", pady=10)

    def resize_scroll_window(self, event):
        canvas_width = event.width
        self.canvas.itemconfig(self.scrollable_window, width=canvas_width)

    def toggle_old_gpa(self):
        if self.old_gpa_option.get() == "yes":
            self.old_gpa_frame.grid(row=1, column=0, columnspan=3, pady=5)
        else:
            self.old_gpa_frame.grid_forget()

    def generate_subject_inputs(self):
        for widget in self.scrollable_subjects_frame.winfo_children():
            widget.destroy()
        self.subject_entries.clear()

        try:
            count = int(self.subject_count_var.get())
            if count <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Please enter a valid number of subjects.")
            return

        for i in range(count):
            grade_var = tk.StringVar()
            hour_var = tk.StringVar()

            container = ttk.Frame(self.scrollable_subjects_frame)
            container.pack(pady=5)

            inner_frame = ttk.Frame(container)
            inner_frame.pack()

            ttk.Label(inner_frame, text=f"Subject {i + 1} GPA:").grid(row=0, column=0, padx=5)
            ttk.Combobox(inner_frame, textvariable=grade_var, values=list(grade_map.keys()), state="readonly", width=5).grid(row=0, column=1, padx=5)
            ttk.Label(inner_frame, text="Hours:").grid(row=0, column=2, padx=5)
            ttk.Entry(inner_frame, textvariable=hour_var, width=6).grid(row=0, column=3, padx=5)

            self.subject_entries.append((grade_var, hour_var))

    def calculate_gpa(self):
        total_points = 0
        total_hours = 0

        try:
            for i, (gpa_var, hour_var) in enumerate(self.subject_entries):
                grade = gpa_var.get().strip().upper()
                hours = float(hour_var.get())

                if grade not in grade_map:
                    raise ValueError(f"Invalid grade '{grade}' at subject {i + 1}")

                total_points += grade_map[grade] * hours
                total_hours += hours

            if self.old_gpa_option.get() == "yes":
                old_gpa = float(self.old_gpa_entry.get())
                if old_gpa > 4.0:
                    raise ValueError("Old GPA cannot be greater than 4.0")
                old_hours = float(self.old_hours_entry.get())
                total_points += old_gpa * old_hours
                total_hours += old_hours

            if total_hours == 0:
                raise ZeroDivisionError

            final_gpa = total_points / total_hours
            self.result_label.config(text=f"Your GPA is: {final_gpa:.2f}")

        except ValueError as ve:
            messagebox.showerror("Input Error", str(ve))
        except ZeroDivisionError:
            messagebox.showerror("Calculation Error", "Total hours cannot be zero.")
        except:
            messagebox.showerror("Error", "Something went wrong during calculation.")

root = tk.Tk()
app = GPACalculatorApp(root)
root.mainloop()
