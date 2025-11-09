import tkinter as tk
from tkinter import messagebox

# ---------------- Quiz Data ----------------
quiz_data = [
    {"question": "In Backtracking, if a solution does not satisfy the constraints, we:",
     "options": ["Continue searching", "Backtrack", "Stop execution", "Restart the algorithm"], "answer": "Backtrack"},
    {"question": "The Branch and Bound method differs from Backtracking mainly in:",
     "options": ["Type of problems solved", "Use of bounding function", "Recursive structure", "Implementation language"], "answer": "Use of bounding function"},
    {"question": "The time complexity of the 8-Queens Backtracking algorithm in the worst case is approximately:",
     "options": ["O(n)", "O(n²)", "O(n!)", "O(2ⁿ)"], "answer": "O(n!)"},
    {"question": "Which of the following problems can be efficiently solved using Backtracking?",
     "options": ["Matrix Chain Multiplication", "Sudoku Solver", "Dijkstra’s Algorithm", "Merge Sort"], "answer": "Sudoku Solver"},
    {"question": "Branch and Bound is mainly used for which type of problems?",
     "options": ["Constraint Satisfaction", "Optimization Problems", "String Matching Problems", "Sorting Problems"], "answer": "Optimization Problems"},
    {"question": "The first problem proven to be NP-Complete was:",
     "options": ["Travelling Salesperson Problem (TSP)", "Hamiltonian Cycle", "SAT (Boolean Satisfiability Problem)", "Clique Problem"], "answer": "SAT (Boolean Satisfiability Problem)"},
    {"question": "In computational complexity, “P ⊆ NP” means:",
     "options": ["All NP problems are polynomial-time solvable", "Every problem solvable in polynomial time is also in NP", "NP problems are easier than P", "NP problems are undecidable"], "answer": "Every problem solvable in polynomial time is also in NP"},
    {"question": "Which of the following scheduling problems is NP-Hard?",
     "options": ["CPU Round Robin Scheduling", "Job Shop Scheduling", "Shortest Job First Scheduling", "Preemptive Scheduling"], "answer": "Job Shop Scheduling"},
    {"question": "Which of the following statements about NP-Complete problems is true?",
     "options": ["All NP-Complete problems can be solved in constant time.", "If one NP-Complete problem is solved in polynomial time, all NP problems can be.", "NP-Complete problems are easier than P problems.", "NP-Complete problems have no relation to P."], "answer": "If one NP-Complete problem is solved in polynomial time, all NP problems can be."},
    {"question": "The Travelling Salesperson Problem (TSP) is classified as:",
     "options": ["P problem", "NP problem", "NP-Complete (decision version) and NP-Hard (optimization version)", "Undecidable problem"], "answer": "NP-Complete (decision version) and NP-Hard (optimization version)"}
]

# ---------------- Variables ----------------
current_question = 0
score = 0
user_name = ""

# ---------------- Colors and Styles ----------------
BG_COLOR = "#1E1E2E"
CARD_COLOR = "#2E2E3E"
BTN_COLOR = "#4CAF50"
ACCENT_COLOR = "#00BFA6"
TEXT_COLOR = "#FFFFFF"
FONT_TITLE = ("Segoe UI", 24, "bold")
FONT_NORMAL = ("Segoe UI", 13)
FONT_BTN = ("Segoe UI", 12, "bold")

# ---------------- Root Setup ----------------
root = tk.Tk()
root.title("Technical Training Quiz App")
root.geometry("800x550")
root.config(bg=BG_COLOR)
root.resizable(False, False)

# ---------- Helper: create card ----------
def make_card(parent, width=650, height=420):
    card = tk.Frame(parent, bg=CARD_COLOR, bd=0, highlightthickness=0)
    card.place(relx=0.5, rely=0.5, anchor="center", width=width, height=height)
    return card

# ---------- Animation helpers ----------
def animate_slide_out_in(from_card, to_card, direction=1, steps=18, step_delay=12, final_hide=True):
    start_from = 0.5
    start_to = 0.5 + (-direction) * 1.2
    to_card.place_configure(relx=start_to)
    step = 0

    def step_anim():
        nonlocal step
        step += 1
        t = step / steps
        interp = (1 - (1 - t) * (1 - t))
        from_relx = start_from + direction * interp * 1.2
        to_relx = start_to + direction * interp * 1.2
        from_card.place_configure(relx=from_relx)
        to_card.place_configure(relx=to_relx)
        if step < steps:
            root.after(step_delay, step_anim)
        else:
            to_card.place_configure(relx=0.5)
            if final_hide:
                try:
                    from_card.master.pack_forget()
                except Exception:
                    pass
            try:
                to_card.master.pack(fill="both", expand=True)
            except Exception:
                pass

    to_card.master.pack(fill="both", expand=True)
    step_anim()

def animate_zoom(card, from_scale=0.85, to_scale=1.0, steps=10, step_delay=20):
    orig_info = card.place_info()
    width = int(orig_info.get("width", 650))
    height = int(orig_info.get("height", 420))
    step = 0

    def step_anim():
        nonlocal step
        step += 1
        t = step / steps
        interp = from_scale + (to_scale - from_scale) * t
        new_w = int(width * interp)
        new_h = int(height * interp)
        card.place_configure(width=new_w, height=new_h)
        if step < steps:
            root.after(step_delay, step_anim)
        else:
            card.place_configure(width=width, height=height)

    step_anim()

# ---------------- FRAMES ----------------
name_frame = tk.Frame(root, bg=BG_COLOR)
quiz_frame = tk.Frame(root, bg=BG_COLOR)
score_frame = tk.Frame(root, bg=BG_COLOR)
name_frame.pack(fill="both", expand=True)

# ---------------- Cards ----------------
name_card = make_card(name_frame, 650, 380)
quiz_card = make_card(quiz_frame, 650, 440)
score_card = make_card(score_frame, 650, 380)

# ---------------- Name Card UI ----------------
tk.Label(name_card, text="🧠 Enter Your Name to Start the Quiz", font=FONT_TITLE, bg=CARD_COLOR, fg=ACCENT_COLOR).pack(pady=30)
tk.Label(name_card, text="Name", font=FONT_NORMAL, bg=CARD_COLOR, fg=TEXT_COLOR).pack(pady=(10, 5))

name_entry = tk.Entry(name_card, font=FONT_NORMAL, width=28, justify="center", bd=0, relief="flat")
name_entry.pack(pady=8)
name_entry.config(highlightbackground=ACCENT_COLOR, highlightthickness=2)

def start_quiz():
    global user_name
    user_name = name_entry.get().strip()
    if user_name == "":
        messagebox.showwarning("Missing Name", "Please enter your name to continue.")
        return
    animate_slide_out_in(name_card, quiz_card, direction=-1)
    show_question(0)

tk.Button(name_card, text="Start Quiz", command=start_quiz, font=FONT_BTN,
          bg=BTN_COLOR, fg="white", width=16, bd=0, relief="flat", cursor="hand2").pack(pady=25)

# ---------------- Quiz Card UI ----------------
question_label = tk.Label(quiz_card, text="", font=("Segoe UI", 15, "bold"),
                          wraplength=560, bg=CARD_COLOR, fg=TEXT_COLOR, justify="center")
question_label.pack(pady=18)

var = tk.StringVar()
option_buttons = []
for i in range(4):
    rb = tk.Radiobutton(quiz_card, text="", variable=var, value="",
                        font=FONT_NORMAL, bg=CARD_COLOR, fg=TEXT_COLOR,
                        indicatoron=0, width=36, pady=10, bd=0, relief="flat",
                        activebackground=ACCENT_COLOR, selectcolor=ACCENT_COLOR,
                        cursor="hand2")
    rb.pack(pady=6)
    option_buttons.append(rb)

button_frame = tk.Frame(quiz_card, bg=CARD_COLOR)
button_frame.pack(pady=12)

def next_question_action():
    global current_question, score
    selected = var.get()
    if selected == "":
        messagebox.showinfo("No Selection", "Please select an answer.")
        return

    if selected == quiz_data[current_question]["answer"]:
        score += 1
        for btn in option_buttons:
            if btn["text"] == selected:
                btn.config(bg="#2ECC71")
    else:
        for btn in option_buttons:
            if btn["text"] == selected:
                btn.config(bg="#E74C3C")
            if btn["text"] == quiz_data[current_question]["answer"]:
                btn.config(bg="#2ECC71")

    animate_zoom(quiz_card, from_scale=0.98, to_scale=1.0, steps=6, step_delay=18)

    def after_delay():
        show_next()
    root.after(550, after_delay)

next_button = tk.Button(button_frame, text="Next →", command=next_question_action,
                        font=FONT_BTN, bg=BTN_COLOR, fg="white", width=14,
                        bd=0, relief="flat", cursor="hand2")
next_button.pack()

# ---------------- Score Card UI ----------------
score_label = tk.Label(score_card, text="", font=("Segoe UI", 20, "bold"),
                       bg=CARD_COLOR, fg=ACCENT_COLOR, wraplength=560, justify="center")
score_label.pack(pady=40)

def restart_quiz():
    global current_question, score
    current_question = 0
    score = 0
    animate_slide_out_in(score_card, quiz_card, direction=-1)
    show_question(0)

tk.Button(score_card, text="↻ Restart Quiz", command=restart_quiz, font=FONT_BTN,
          bg=BTN_COLOR, fg="white", width=18, bd=0, relief="flat", cursor="hand2").pack(pady=6)
tk.Button(score_card, text="✖ Exit", command=root.destroy, font=FONT_BTN,
          bg="#E74C3C", fg="white", width=18, bd=0, relief="flat", cursor="hand2").pack(pady=6)

# ---------------- Quiz Logic ----------------
def show_question(q_index):
    question_label.config(text=f"Q{q_index+1}. {quiz_data[q_index]['question']}")
    var.set("")
    for i, opt_text in enumerate(quiz_data[q_index]["options"]):
        option_buttons[i].config(text=opt_text, value=opt_text, bg=CARD_COLOR, fg=TEXT_COLOR)

def show_next():
    global current_question
    current_question += 1
    if current_question < len(quiz_data):
        show_question(current_question)
        animate_zoom(quiz_card, from_scale=0.95, to_scale=1.0, steps=8, step_delay=18)
    else:
        percentage = (score / len(quiz_data)) * 100
        msg = f"Hey {user_name}, you scored {score}/{len(quiz_data)} points!\nYour percentage: {percentage:.2f}%"
        score_label.config(text=msg)
        animate_slide_out_in(quiz_card, score_card, direction=1)

        if percentage < 35:
            retake = messagebox.askyesno("Low Score", "Your score is below 35%. Would you like to retake the quiz?")
            if retake:
                restart_quiz()
            else:
                root.destroy()

# ---------------- Init ----------------
name_entry.focus_set()
root.mainloop()
