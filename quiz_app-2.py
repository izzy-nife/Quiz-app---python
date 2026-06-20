import tkinter as tk
from tkinter import messagebox
import random

# ─── QUESTIONS ───────────────────────────────────────────────
QUESTIONS = [
    {
        "question":    "Which type of analysis uses pros and cons to evaluate a decision?",
        "options":     ["Risk analysis", "Cost and benefit analysis", "SWOT analysis", "Root cause analysis"],
        "answer":      "Cost and benefit analysis",
        "explanation": "Cost and benefit analysis directly weighs pros and cons.\n\nRisk analysis focuses on hazards, SWOT covers strengths and weaknesses, and root cause analysis looks for underlying causes of problems."
    },
    {
        "question":    "Which of the following cannot load an operating system?",
        "options":     ["External storage", "Compact disc", "Primary storage", "Secondary storage"],
        "answer":      "Primary storage",
        "explanation": "Primary storage (RAM) is volatile — it loses data without power and cannot load an OS on its own.\n\nExternal storage, CDs, and secondary storage are all non-volatile and can store and load an OS."
    },
    {
        "question":    "The most vital requirement for a brainstorming session is?",
        "options":     ["A structured agenda", "A free and open environment where all ideas are accepted", "A designated leader to filter ideas", "Prior knowledge of the solution"],
        "answer":      "A free and open environment where all ideas are accepted",
        "explanation": "Brainstorming requires a judgment-free environment so ideas flow freely.\n\nStructure, filtering, or requiring prior knowledge all limit creative thinking."
    },
    {
        "question":    "What is the function of a device driver?",
        "options":     ["To store data permanently", "To allow the operating system to communicate with hardware devices", "To provide internet connectivity", "To manage user accounts"],
        "answer":      "To allow the operating system to communicate with hardware devices",
        "explanation": "Device drivers act as translators between the OS and hardware.\n\nWithout them, the OS would not know how to interact with devices like printers or keyboards."
    },
    {
        "question":    "Even though Fermi estimation has a problem of approximation, what is its main advantage?",
        "options":     ["It gives exact answers", "It allows quick reasonable estimates without precise data", "It requires no mathematical knowledge", "It is only used in physics"],
        "answer":      "It allows quick reasonable estimates without precise data",
        "explanation": "Fermi estimation is useful when exact data is unavailable — it gives a quick, reasonable ballpark figure.\n\nIt still requires basic math and is used across many fields, not just physics."
    },
    {
        "question":    "What is a conceptual skill required when solving arithmetic problems?",
        "options":     ["Memorization of formulas only", "Understanding the underlying mathematical relationships and concepts", "Speed of calculation", "Use of a calculator"],
        "answer":      "Understanding the underlying mathematical relationships and concepts",
        "explanation": "Conceptual understanding means knowing why a method works, not just how to apply it.\n\nThis allows you to solve unfamiliar problems — memorization and speed alone cannot do that."
    },
    {
        "question":    "Which of the following best describes an algorithm?",
        "options":     ["A programming language", "A step-by-step procedure for solving a problem", "A type of hardware", "A database management system"],
        "answer":      "A step-by-step procedure for solving a problem",
        "explanation": "An algorithm is a clear, ordered set of steps to solve a problem.\n\nIt exists independently of any programming language or hardware."
    },
    {
        "question":    "Which storage type loses its data when power is turned off?",
        "options":     ["Hard disk", "ROM", "RAM", "Flash drive"],
        "answer":      "RAM",
        "explanation": "RAM is volatile — all data is lost the moment power is cut.\n\nHard disks, ROM, and flash drives are non-volatile and retain data without power."
    },
    {
        "question":    "What is the first step in computational problem solving?",
        "options":     ["Writing the code", "Testing the solution", "Understanding and defining the problem", "Implementing the algorithm"],
        "answer":      "Understanding and defining the problem",
        "explanation": "You cannot solve a problem you have not clearly defined.\n\nRushing to code or implement without understanding the problem leads to wrong or incomplete solutions."
    },
    {
        "question":    "The process of breaking a problem into smaller parts to make it easier to solve is known as?",
        "options":     ["Abstraction", "Decomposition", "Recursion", "Iteration"],
        "answer":      "Decomposition",
        "explanation": "Decomposition breaks a complex problem into smaller, manageable pieces.\n\nAbstraction hides unnecessary detail, recursion is a function calling itself, and iteration repeats a set of steps."
    },
]

# ─── COLOURS ─────────────────────────────────────────────────
BG              = "#f5f5f5"
CARD_BG         = "#ffffff"
ACCENT          = "#4f46e5"
BTN_DEFAULT_BG  = "#f0f0f0"
BTN_DEFAULT_FG  = "#1a1a2e"
BTN_SELECTED_BG = "#e0e7ff"
BTN_SELECTED_FG = "#3730a3"
BTN_SELECTED_BD = "#4f46e5"
BTN_CORRECT_BG  = "#d4edda"
BTN_CORRECT_FG  = "#155724"
BTN_WRONG_BG    = "#f8d7da"
BTN_WRONG_FG    = "#721c24"
EXPLAIN_BG      = "#eef2ff"
EXPLAIN_FG      = "#3730a3"
NAV_BTN_BG      = "#e0e7ff"
NAV_BTN_FG      = "#3730a3"
SUBMIT_BG       = "#4f46e5"
SUBMIT_FG       = "#ffffff"

FONT_Q      = ("Helvetica", 15, "bold")
FONT_OPT    = ("Helvetica", 13)
FONT_SMALL  = ("Helvetica", 11)
FONT_TITLE  = ("Helvetica", 22, "bold")
FONT_BIG    = ("Helvetica", 52, "bold")
FONT_NAV    = ("Helvetica", 12, "bold")
FONT_EXPL   = ("Helvetica", 12)


# ─── APP ─────────────────────────────────────────────────────
class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz App")
        self.root.state("zoomed")          # maximized window
        self.root.configure(bg=BG)

        self.questions    = random.sample(QUESTIONS, len(QUESTIONS))
        self.user_answers = [None] * len(self.questions)  # stores picked answers
        self.current      = 0
        self.mode         = "quiz"   # "quiz" or "review"

        self._build_ui()
        self._load_question()

    # ── Build UI skeleton ─────────────────────────────────────
    def _build_ui(self):
        # ── Top bar ──────────────────────────────────────────
        self.top_bar = tk.Frame(self.root, bg=BG)
        self.top_bar.pack(fill="x", padx=40, pady=(24, 0))

        self.progress_label = tk.Label(
            self.top_bar, text="", font=FONT_SMALL,
            bg=BG, fg="#666666"
        )
        self.progress_label.pack(side="left")

        self.mode_label = tk.Label(
            self.top_bar, text="", font=("Helvetica", 11, "bold"),
            bg=BG, fg=ACCENT
        )
        self.mode_label.pack(side="right")

        # ── Progress bar ──────────────────────────────────────
        self.bar_frame = tk.Frame(self.root, bg="#e0e0e0", height=6)
        self.bar_frame.pack(fill="x", padx=40, pady=(8, 20))
        self.bar_frame.pack_propagate(False)

        self.bar_fill = tk.Frame(self.bar_frame, bg=ACCENT, height=6)
        self.bar_fill.place(x=0, y=0, relheight=1, width=0)

        # ── Question card ─────────────────────────────────────
        self.card = tk.Frame(
            self.root, bg=CARD_BG,
            padx=30, pady=24,
            highlightbackground="#e0e0e0",
            highlightthickness=1
        )
        self.card.pack(fill="x", padx=40, pady=(0, 16))

        self.q_label = tk.Label(
            self.card, text="",
            font=FONT_Q, bg=CARD_BG, fg="#1a1a2e",
            wraplength=900, justify="left", anchor="w"
        )
        self.q_label.pack(fill="x")

        # ── Answer buttons ────────────────────────────────────
        self.opt_btns = []
        for i in range(4):
            btn = tk.Button(
                self.root, text="",
                font=FONT_OPT,
                bg=BTN_DEFAULT_BG, fg=BTN_DEFAULT_FG,
                activebackground=BTN_SELECTED_BG,
                activeforeground=BTN_SELECTED_FG,
                relief="flat", bd=0,
                cursor="hand2",
                wraplength=860,
                anchor="w",
                padx=20, pady=12,
                command=lambda idx=i: self._select_answer(idx)
            )
            btn.pack(fill="x", padx=40, pady=4)
            self.opt_btns.append(btn)

        # ── Explanation box (review mode only) ────────────────
        self.explain_frame = tk.Frame(
            self.root, bg=EXPLAIN_BG,
            padx=20, pady=12,
            highlightbackground="#c7d2fe",
            highlightthickness=1
        )
        self.explain_label = tk.Label(
            self.explain_frame, text="",
            font=FONT_EXPL, bg=EXPLAIN_BG, fg=EXPLAIN_FG,
            wraplength=860, justify="left", anchor="w"
        )
        self.explain_label.pack(fill="x")

        # ── Navigation row ────────────────────────────────────
        self.nav_frame = tk.Frame(self.root, bg=BG)
        self.nav_frame.pack(fill="x", padx=40, pady=(16, 0))

        self.prev_btn = tk.Button(
            self.nav_frame, text="← Previous",
            font=FONT_NAV,
            bg=NAV_BTN_BG, fg=NAV_BTN_FG,
            activebackground="#c7d2fe",
            relief="flat", bd=0,
            cursor="hand2",
            padx=20, pady=10,
            command=self._go_prev
        )
        self.prev_btn.pack(side="left")

        self.next_btn = tk.Button(
            self.nav_frame, text="Next →",
            font=FONT_NAV,
            bg=ACCENT, fg="#ffffff",
            activebackground="#3730a3",
            relief="flat", bd=0,
            cursor="hand2",
            padx=20, pady=10,
            command=self._go_next
        )
        self.next_btn.pack(side="right")

        self.submit_btn = tk.Button(
            self.nav_frame, text="Submit Quiz",
            font=FONT_NAV,
            bg="#16a34a", fg="#ffffff",
            activebackground="#15803d",
            relief="flat", bd=0,
            cursor="hand2",
            padx=20, pady=10,
            command=self._confirm_submit
        )

    # ── Load current question ─────────────────────────────────
    def _load_question(self):
        total = len(self.questions)
        num   = self.current + 1
        q     = self.questions[self.current]

        # Progress bar
        self.bar_frame.update_idletasks()
        bar_w = self.bar_frame.winfo_width()
        self.bar_fill.place(width=int((num / total) * bar_w))

        # Labels
        self.progress_label.config(text=f"Question {num} of {total}")

        if self.mode == "quiz":
            self.mode_label.config(text="Quiz Mode")
        else:
            self.mode_label.config(text="Review Mode")

        self.q_label.config(text=q["question"])

        # Shuffle options (keep consistent per question using index seed)
        rng = random.Random(self.questions.index(q))
        self.shuffled = rng.sample(q["options"], len(q["options"]))

        # Draw option buttons
        for i, btn in enumerate(self.opt_btns):
            btn.config(
                text=f"  {chr(65+i)}.  {self.shuffled[i]}",
                relief="flat", bd=0,
                state="normal",
                cursor="hand2"
            )

        if self.mode == "quiz":
            self._draw_quiz_buttons()
        else:
            self._draw_review_buttons()

        # Navigation visibility
        self.prev_btn.pack_forget()
        self.next_btn.pack_forget()
        self.submit_btn.pack_forget()

        if self.current > 0:
            self.prev_btn.pack(side="left")

        if self.mode == "review":
            # Always show next in review, or close at end
            if self.current < total - 1:
                self.next_btn.pack(side="right")
            else:
                close_btn = tk.Button(
                    self.nav_frame, text="✓ Done",
                    font=FONT_NAV,
                    bg=ACCENT, fg="#ffffff",
                    activebackground="#3730a3",
                    relief="flat", bd=0,
                    cursor="hand2",
                    padx=20, pady=10,
                    command=self._show_results
                )
                close_btn.pack(side="right")
        else:
            # Quiz mode nav
            if self.current < total - 1:
                self.next_btn.pack(side="right")
            else:
                # Last question — always show submit
                self.submit_btn.pack(side="right")

    # ── Draw buttons in quiz mode (show selection, no feedback) ──
    def _draw_quiz_buttons(self):
        self.explain_frame.pack_forget()
        saved = self.user_answers[self.current]

        for i, btn in enumerate(self.opt_btns):
            opt = self.shuffled[i]
            if saved == opt:
                btn.config(
                    bg=BTN_SELECTED_BG, fg=BTN_SELECTED_FG,
                    highlightbackground=BTN_SELECTED_BD,
                    highlightthickness=2, relief="solid"
                )
            else:
                btn.config(
                    bg=BTN_DEFAULT_BG, fg=BTN_DEFAULT_FG,
                    highlightthickness=0, relief="flat"
                )

    # ── Draw buttons in review mode (show correct/wrong) ─────
    def _draw_review_buttons(self):
        q       = self.questions[self.current]
        correct = q["answer"]
        saved   = self.user_answers[self.current]

        for i, btn in enumerate(self.opt_btns):
            opt = self.shuffled[i]
            if opt == correct:
                btn.config(bg=BTN_CORRECT_BG, fg=BTN_CORRECT_FG,
                           highlightthickness=0, relief="flat",
                           state="disabled", cursor="arrow")
            elif opt == saved:
                btn.config(bg=BTN_WRONG_BG, fg=BTN_WRONG_FG,
                           highlightthickness=0, relief="flat",
                           state="disabled", cursor="arrow")
            else:
                btn.config(bg=BTN_DEFAULT_BG, fg="#aaaaaa",
                           highlightthickness=0, relief="flat",
                           state="disabled", cursor="arrow")

        # Result label
        if saved == correct:
            result_text = "✅  Correct!"
            result_fg   = "#155724"
        else:
            result_text = f"❌  Wrong — correct answer: {correct}"
            result_fg   = "#721c24"

        self.explain_label.config(
            text=f"{result_text}\n\n💡  {q['explanation']}"
        )
        self.explain_label.config(fg=result_fg if "Correct" in result_text else EXPLAIN_FG)

        # Show result + explanation together
        self.explain_label.config(
            text=f"{result_text}\n\n💡  {q['explanation']}",
            fg=EXPLAIN_FG
        )
        self.explain_frame.pack(fill="x", padx=40, pady=(8, 0))

    # ── Select an answer ──────────────────────────────────────
    def _select_answer(self, idx):
        if self.mode == "review":
            return

        self.user_answers[self.current] = self.shuffled[idx]
        self._draw_quiz_buttons()

    # ── Navigation ────────────────────────────────────────────
    def _go_next(self):
        if self.current < len(self.questions) - 1:
            self.current += 1
            self._load_question()

    def _go_prev(self):
        if self.current > 0:
            self.current -= 1
            self._load_question()

    # ── Submit confirmation ───────────────────────────────────
    def _confirm_submit(self):
        unanswered = self.user_answers.count(None)

        if unanswered > 0:
            msg = f"You have {unanswered} unanswered question(s).\n\nAre you sure you want to submit?"
        else:
            msg = "Are you sure you want to submit your quiz?"

        confirmed = messagebox.askyesno("Submit Quiz", msg)
        if confirmed:
            self._show_results()

    # ── Results screen ────────────────────────────────────────
    def _show_results(self):
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()

        total   = len(self.questions)
        score   = sum(
            1 for i, q in enumerate(self.questions)
            if self.user_answers[i] == q["answer"]
        )
        pct = int((score / total) * 100)

        if pct == 100:
            msg, color = "Perfect Score! 🎉", "#155724"
        elif pct >= 70:
            msg, color = "Great job! 👏", "#4f46e5"
        elif pct >= 50:
            msg, color = "Not bad — keep practising!", "#92400e"
        else:
            msg, color = "Keep studying, you'll get there!", "#721c24"

        # Results card
        outer = tk.Frame(self.root, bg=BG)
        outer.pack(expand=True)

        card = tk.Frame(outer, bg=CARD_BG, padx=60, pady=50,
                        highlightbackground="#e0e0e0", highlightthickness=1)
        card.pack(padx=40, pady=40)

        tk.Label(card, text="Quiz Complete",
                 font=FONT_TITLE, bg=CARD_BG, fg="#1a1a2e").pack(pady=(0, 10))

        tk.Label(card, text=f"{score}/{total}",
                 font=FONT_BIG, bg=CARD_BG, fg=color).pack()

        tk.Label(card, text=f"{pct}%",
                 font=("Helvetica", 16), bg=CARD_BG, fg="#888888").pack(pady=(4, 10))

        tk.Label(card, text=msg,
                 font=("Helvetica", 14, "bold"), bg=CARD_BG, fg=color).pack(pady=(0, 30))

        # Buttons row
        btn_row = tk.Frame(card, bg=CARD_BG)
        btn_row.pack()

        tk.Button(
            btn_row, text="📋  Check Corrections",
            font=FONT_NAV,
            bg=ACCENT, fg="#ffffff",
            activebackground="#3730a3",
            relief="flat", bd=0,
            cursor="hand2",
            padx=20, pady=12,
            command=lambda: self._start_review(score)
        ).pack(side="left", padx=8)

        tk.Button(
            btn_row, text="↺  Restart",
            font=FONT_NAV,
            bg=NAV_BTN_BG, fg=NAV_BTN_FG,
            activebackground="#c7d2fe",
            relief="flat", bd=0,
            cursor="hand2",
            padx=20, pady=12,
            command=self._restart
        ).pack(side="left", padx=8)

    # ── Start review mode ─────────────────────────────────────
    def _start_review(self, score):
        # Clear and rebuild UI in review mode
        for widget in self.root.winfo_children():
            widget.destroy()

        self.mode    = "review"
        self.current = 0
        self._build_ui()
        self._load_question()

    # ── Restart ───────────────────────────────────────────────
    def _restart(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.__init__(self.root)


# ─── RUN ─────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
