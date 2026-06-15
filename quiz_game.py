import tkinter as tk
from tkinter import messagebox
import time
import random

# ── Question Bank ──────────────────────────────────────────────────────────────
QUESTIONS = {
    "Science": {
        "Easy": [
            {"q": "What is the chemical symbol for water?", "opts": ["H2O", "CO2", "NaCl", "O2"], "ans": 0},
            {"q": "What planet is closest to the Sun?", "opts": ["Venus", "Earth", "Mars", "Mercury"], "ans": 3},
            {"q": "What gas do plants absorb from the atmosphere?", "opts": ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"], "ans": 2},
            {"q": "How many bones are in the adult human body?", "opts": ["196", "206", "216", "226"], "ans": 1},
            {"q": "What is the boiling point of water (°C)?", "opts": ["90", "95", "100", "110"], "ans": 2},
        ],
        "Medium": [
            {"q": "What is the speed of light (approx)?", "opts": ["300,000 km/s", "150,000 km/s", "500,000 km/s", "100,000 km/s"], "ans": 0},
            {"q": "What is the atomic number of Carbon?", "opts": ["4", "6", "8", "12"], "ans": 1},
            {"q": "Which planet has the most moons?", "opts": ["Jupiter", "Saturn", "Uranus", "Neptune"], "ans": 1},
            {"q": "What is DNA short for?", "opts": ["Deoxyribonucleic Acid", "Dynamic Nucleic Acid", "Dual Nitrogen Acid", "Dense Nucleotide Array"], "ans": 0},
            {"q": "What is the powerhouse of the cell?", "opts": ["Nucleus", "Ribosome", "Mitochondria", "Golgi body"], "ans": 2},
        ],
        "Hard": [
            {"q": "What is Avogadro's number?", "opts": ["6.022 × 10²³", "3.14 × 10²³", "9.81 × 10²³", "1.67 × 10²³"], "ans": 0},
            {"q": "Which element has atomic number 79?", "opts": ["Silver", "Platinum", "Gold", "Copper"], "ans": 2},
            {"q": "What is the half-life of Carbon-14?", "opts": ["1,430 years", "3,700 years", "5,730 years", "8,200 years"], "ans": 2},
            {"q": "What type of bond holds water molecules together?", "opts": ["Ionic", "Covalent", "Hydrogen", "Metallic"], "ans": 2},
            {"q": "What is the Heisenberg Uncertainty Principle about?", "opts": ["Speed of light", "Position and momentum", "Energy levels", "Wave frequency"], "ans": 1},
        ],
    },
    "History": {
        "Easy": [
            {"q": "In what year did World War II end?", "opts": ["1943", "1944", "1945", "1946"], "ans": 2},
            {"q": "Who was the first President of the United States?", "opts": ["Thomas Jefferson", "John Adams", "George Washington", "Benjamin Franklin"], "ans": 2},
            {"q": "Which country gifted the Statue of Liberty to the USA?", "opts": ["England", "Germany", "Spain", "France"], "ans": 3},
            {"q": "Who painted the Mona Lisa?", "opts": ["Michelangelo", "Raphael", "Leonardo da Vinci", "Donatello"], "ans": 2},
            {"q": "In which year did the Berlin Wall fall?", "opts": ["1987", "1988", "1989", "1990"], "ans": 2},
        ],
        "Medium": [
            {"q": "What ancient wonder was located in Alexandria?", "opts": ["The Colossus", "The Lighthouse", "The Mausoleum", "The Garden"], "ans": 1},
            {"q": "Who wrote the Communist Manifesto?", "opts": ["Lenin", "Stalin", "Marx & Engels", "Trotsky"], "ans": 2},
            {"q": "Which empire was ruled by Genghis Khan?", "opts": ["Ottoman", "Roman", "Mongol", "Persian"], "ans": 2},
            {"q": "In what year did the Titanic sink?", "opts": ["1910", "1911", "1912", "1913"], "ans": 2},
            {"q": "What was the name of the first artificial satellite?", "opts": ["Apollo", "Sputnik", "Vostok", "Explorer"], "ans": 1},
        ],
        "Hard": [
            {"q": "Who was the last Tsar of Russia?", "opts": ["Alexander III", "Nicholas I", "Nicholas II", "Alexander II"], "ans": 2},
            {"q": "The Battle of Hastings was fought in which year?", "opts": ["1055", "1066", "1077", "1088"], "ans": 1},
            {"q": "Who was the founder of the Mughal Empire?", "opts": ["Akbar", "Humayun", "Babur", "Shah Jahan"], "ans": 2},
            {"q": "The Treaty of Versailles was signed in what year?", "opts": ["1917", "1918", "1919", "1920"], "ans": 2},
            {"q": "Who was the first female Prime Minister of UK?", "opts": ["Angela Merkel", "Margaret Thatcher", "Theresa May", "Golda Meir"], "ans": 1},
        ],
    },
    "Sports": {
        "Easy": [
            {"q": "How many players are on a basketball team on court?", "opts": ["4", "5", "6", "7"], "ans": 1},
            {"q": "In which sport do you use a shuttlecock?", "opts": ["Tennis", "Squash", "Badminton", "Volleyball"], "ans": 2},
            {"q": "How many minutes in a standard football (soccer) match?", "opts": ["80", "90", "100", "110"], "ans": 1},
            {"q": "How many rings are on the Olympic flag?", "opts": ["4", "5", "6", "7"], "ans": 1},
            {"q": "What sport is played at Wimbledon?", "opts": ["Cricket", "Golf", "Tennis", "Polo"], "ans": 2},
        ],
        "Medium": [
            {"q": "In which city were the 2008 Summer Olympics held?", "opts": ["Tokyo", "Athens", "Sydney", "Beijing"], "ans": 3},
            {"q": "How many Grand Slam tournaments are there in tennis?", "opts": ["2", "3", "4", "5"], "ans": 2},
            {"q": "What is the maximum score per frame in bowling?", "opts": ["20", "25", "30", "35"], "ans": 2},
            {"q": "What country invented the game of chess?", "opts": ["China", "Persia", "India", "Greece"], "ans": 2},
            {"q": "How many holes are in a standard round of golf?", "opts": ["9", "12", "18", "24"], "ans": 2},
        ],
        "Hard": [
            {"q": "Who holds the record for most Olympic gold medals?", "opts": ["Usain Bolt", "Michael Phelps", "Carl Lewis", "Mark Spitz"], "ans": 1},
            {"q": "Which country won the first FIFA World Cup (1930)?", "opts": ["Brazil", "Argentina", "Italy", "Uruguay"], "ans": 3},
            {"q": "How long is a marathon (km)?", "opts": ["40.195", "42.195", "44.195", "46.195"], "ans": 1},
            {"q": "Which sport uses the term 'love' for zero?", "opts": ["Cricket", "Badminton", "Tennis", "Squash"], "ans": 2},
            {"q": "In which year did Michael Jordan retire for the last time?", "opts": ["1999", "2001", "2003", "2005"], "ans": 2},
        ],
    },
    "Tech": {
        "Easy": [
            {"q": "What does CPU stand for?", "opts": ["Central Processing Unit", "Computer Personal Unit", "Central Program Unit", "Core Processing Unit"], "ans": 0},
            {"q": "What does 'www' stand for?", "opts": ["World Wide Web", "World Web Wire", "Wide World Web", "Web World Wide"], "ans": 0},
            {"q": "Which company made the first iPhone?", "opts": ["Samsung", "Google", "Apple", "Nokia"], "ans": 2},
            {"q": "What does 'HTML' stand for?", "opts": ["HyperText Markup Language", "High Tech Modern Language", "HyperText Modern Links", "HyperText Machine Learning"], "ans": 0},
            {"q": "What programming language is known as the 'language of the web'?", "opts": ["Python", "Java", "JavaScript", "C++"], "ans": 2},
        ],
        "Medium": [
            {"q": "What does 'RAM' stand for?", "opts": ["Random Access Memory", "Read Access Module", "Rapid Array Memory", "Runtime Access Memory"], "ans": 0},
            {"q": "Which language was created by Guido van Rossum?", "opts": ["Java", "Ruby", "Python", "Perl"], "ans": 2},
            {"q": "What is the binary representation of the number 10?", "opts": ["1000", "1001", "1010", "1100"], "ans": 2},
            {"q": "What does 'API' stand for?", "opts": ["Application Program Interface", "Automated Program Integration", "Application Protocol Interface", "Advanced Program Interface"], "ans": 0},
            {"q": "Which company developed the Android OS?", "opts": ["Apple", "Microsoft", "Google", "Samsung"], "ans": 2},
        ],
        "Hard": [
            {"q": "What is the time complexity of binary search?", "opts": ["O(n)", "O(n²)", "O(log n)", "O(n log n)"], "ans": 2},
            {"q": "What does 'SQL' stand for?", "opts": ["Structured Query Language", "Simple Query Logic", "System Query Language", "Structured Question Logic"], "ans": 0},
            {"q": "What is the default port for HTTPS?", "opts": ["80", "8080", "443", "8443"], "ans": 2},
            {"q": "Which data structure uses LIFO?", "opts": ["Queue", "Stack", "Array", "Linked List"], "ans": 1},
            {"q": "What does 'OOP' stand for?", "opts": ["Object Oriented Programming", "Object Overloaded Process", "Open Operational Program", "Output Object Protocol"], "ans": 0},
        ],
    },
}

# ── Color Palette ──────────────────────────────────────────────────────────────
BG       = "#1a1a2e"
SURFACE  = "#16213e"
CARD     = "#0f3460"
ACCENT   = "#7c6fcd"
ACCENT2  = "#a78bfa"
SUCCESS  = "#22c55e"
DANGER   = "#ef4444"
WARNING  = "#f59e0b"
TEXT     = "#f0f0f8"
MUTED    = "#9ca3af"
WHITE    = "#ffffff"

TIME_LIMIT = 15  # seconds per question

# ── Main App ───────────────────────────────────────────────────────────────────
class QuizApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("QuizMaster")
        self.geometry("560x680")
        self.resizable(False, False)
        self.configure(bg=BG)

        self.category   = tk.StringVar(value="Science")
        self.difficulty = tk.StringVar(value="Easy")
        self.questions  = []
        self.current    = 0
        self.score      = 0
        self.correct    = 0
        self.timer_val  = TIME_LIMIT
        self.timer_job  = None
        self.start_time = None
        self.answered   = False

        self.frames = {}
        for Screen in (HomeScreen, QuizScreen, ResultScreen):
            frame = Screen(self)
            self.frames[Screen.__name__] = frame
            frame.place(x=0, y=0, width=560, height=680)

        self.show("HomeScreen")

    def show(self, name):
        self.frames[name].tkraise()
        if hasattr(self.frames[name], "on_show"):
            self.frames[name].on_show()

    def start_quiz(self):
        pool = QUESTIONS[self.category.get()][self.difficulty.get()]
        self.questions = random.sample(pool, len(pool))
        self.current   = 0
        self.score     = 0
        self.correct   = 0
        self.start_time = time.time()
        self.show("QuizScreen")
        self.frames["QuizScreen"].load_question()

    def stop_timer(self):
        if self.timer_job:
            self.after_cancel(self.timer_job)
            self.timer_job = None

# ── Home Screen ────────────────────────────────────────────────────────────────
class HomeScreen(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg=BG)
        self._build()

    def _build(self):
        # Header
        tk.Label(self, text="🎯 QuizMaster", font=("Segoe UI", 28, "bold"),
                 bg=BG, fg=ACCENT2).pack(pady=(40, 4))
        tk.Label(self, text="Test your knowledge across topics",
                 font=("Segoe UI", 13), bg=BG, fg=MUTED).pack(pady=(0, 30))

        # Category
        tk.Label(self, text="SELECT CATEGORY", font=("Segoe UI", 10, "bold"),
                 bg=BG, fg=MUTED).pack(anchor="w", padx=50)

        self.cat_btns = {}
        cats = [("🔬 Science","Science"), ("📜 History","History"),
                ("⚽ Sports","Sports"),  ("💻 Tech","Tech")]
        grid = tk.Frame(self, bg=BG)
        grid.pack(padx=50, pady=(6, 24), fill="x")
        for idx, (label, val) in enumerate(cats):
            btn = tk.Button(grid, text=label, font=("Segoe UI", 12),
                            width=12, height=2, relief="flat", cursor="hand2",
                            command=lambda v=val: self._select_cat(v))
            btn.grid(row=idx//2, column=idx%2, padx=5, pady=5, sticky="ew")
            self.cat_btns[val] = btn
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        # Difficulty
        tk.Label(self, text="DIFFICULTY", font=("Segoe UI", 10, "bold"),
                 bg=BG, fg=MUTED).pack(anchor="w", padx=50)
        diff_row = tk.Frame(self, bg=BG)
        diff_row.pack(padx=50, pady=(6, 24), fill="x")
        self.diff_btns = {}
        diffs = [("Easy", SUCCESS), ("Medium", WARNING), ("Hard", DANGER)]
        for label, color in diffs:
            btn = tk.Button(diff_row, text=label, font=("Segoe UI", 12),
                            width=8, height=1, relief="flat", cursor="hand2",
                            command=lambda v=label: self._select_diff(v))
            btn.pack(side="left", padx=5)
            self.diff_btns[label] = btn

        # Stats bar
        self.stats_frame = tk.Frame(self, bg=SURFACE, pady=16)
        self.stats_frame.pack(fill="x", padx=50, pady=(0, 28))
        stats = [("Games", "0"), ("Best Score", "0"), ("Accuracy", "0%")]
        for label, val in stats:
            col = tk.Frame(self.stats_frame, bg=SURFACE)
            col.pack(side="left", expand=True)
            tk.Label(col, text=val, font=("Segoe UI", 18, "bold"),
                     bg=SURFACE, fg=WHITE).pack()
            tk.Label(col, text=label, font=("Segoe UI", 10),
                     bg=SURFACE, fg=MUTED).pack()

        # Start button
        tk.Button(self, text="▶  Start Quiz", font=("Segoe UI", 15, "bold"),
                  bg=ACCENT, fg=WHITE, relief="flat", cursor="hand2",
                  pady=14, command=self.master.start_quiz).pack(fill="x", padx=50)

        self._select_cat("Science")
        self._select_diff("Easy")

    def _select_cat(self, val):
        self.master.category.set(val)
        for k, btn in self.cat_btns.items():
            if k == val:
                btn.configure(bg=ACCENT, fg=WHITE)
            else:
                btn.configure(bg=CARD, fg=TEXT)

    def _select_diff(self, val):
        self.master.difficulty.set(val)
        colors = {"Easy": SUCCESS, "Medium": WARNING, "Hard": DANGER}
        for k, btn in self.diff_btns.items():
            if k == val:
                btn.configure(bg=colors[k], fg=WHITE)
            else:
                btn.configure(bg=CARD, fg=TEXT)

# ── Quiz Screen ────────────────────────────────────────────────────────────────
class QuizScreen(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg=BG)
        self._build()

    def _build(self):
        # Top bar
        top = tk.Frame(self, bg=BG)
        top.pack(fill="x", padx=30, pady=(28, 0))
        tk.Button(top, text="← Quit", font=("Segoe UI", 11),
                  bg=SURFACE, fg=MUTED, relief="flat", cursor="hand2",
                  command=lambda: [self.master.stop_timer(), self.master.show("HomeScreen")]
                  ).pack(side="left")
        self.lbl_counter = tk.Label(top, text="Q 1 / 5", font=("Segoe UI", 11, "bold"),
                                    bg=BG, fg=ACCENT2)
        self.lbl_counter.pack(side="right")

        # Timer arc canvas
        self.timer_canvas = tk.Canvas(self, width=80, height=80, bg=BG, highlightthickness=0)
        self.timer_canvas.pack(pady=(16, 0))
        self.arc = self.timer_canvas.create_arc(8, 8, 72, 72, start=90,
                                                 extent=360, style="arc",
                                                 outline=ACCENT, width=5)
        self.lbl_timer = tk.Label(self, text="15", font=("Segoe UI", 22, "bold"),
                                  bg=BG, fg=ACCENT2)
        self.lbl_timer.place(x=240, y=100, anchor="center")

        # Progress bar
        prog_bg = tk.Frame(self, bg=CARD, height=6)
        prog_bg.pack(fill="x", padx=30, pady=(8, 0))
        self.prog_fill = tk.Frame(prog_bg, bg=ACCENT, height=6)
        self.prog_fill.place(x=0, y=0, relwidth=0.2, height=6)

        # Score
        self.lbl_score = tk.Label(self, text="Score: 0", font=("Segoe UI", 11),
                                  bg=BG, fg=MUTED)
        self.lbl_score.pack(anchor="e", padx=32, pady=(8, 0))

        # Question
        self.lbl_q = tk.Label(self, text="", font=("Segoe UI", 14, "bold"),
                               bg=BG, fg=TEXT, wraplength=480, justify="center")
        self.lbl_q.pack(padx=30, pady=(16, 20))

        # Option buttons
        self.opt_btns = []
        letters = ["A", "B", "C", "D"]
        for i in range(4):
            btn = tk.Button(self, text="", font=("Segoe UI", 12),
                            bg=CARD, fg=TEXT, relief="flat", cursor="hand2",
                            anchor="w", padx=16, pady=10, wraplength=440,
                            command=lambda idx=i: self.answer(idx))
            btn.pack(fill="x", padx=30, pady=4)
            self.opt_btns.append(btn)

        # Feedback
        self.lbl_feedback = tk.Label(self, text="", font=("Segoe UI", 12),
                                     bg=BG, fg=TEXT, wraplength=480, justify="center")
        self.lbl_feedback.pack(pady=(12, 0))

        # Next button
        self.btn_next = tk.Button(self, text="Next →", font=("Segoe UI", 13, "bold"),
                                  bg=ACCENT, fg=WHITE, relief="flat", cursor="hand2",
                                  pady=10, command=self.next_question)
        self.btn_next.pack(fill="x", padx=30, pady=(14, 0))
        self.btn_next.pack_forget()

    def load_question(self):
        app = self.master
        app.answered = False
        q = app.questions[app.current]
        total = len(app.questions)

        self.lbl_counter.config(text=f"Q {app.current+1} / {total}")
        prog = (app.current + 1) / total
        self.prog_fill.place(relwidth=prog)
        self.lbl_score.config(text=f"Score: {app.score}")
        self.lbl_q.config(text=q["q"])
        self.lbl_feedback.config(text="")
        self.btn_next.pack_forget()

        letters = ["A", "B", "C", "D"]
        for i, btn in enumerate(self.opt_btns):
            btn.config(text=f"  {letters[i]}.  {q['opts'][i]}",
                       bg=CARD, fg=TEXT, state="normal")

        # Timer
        app.stop_timer()
        app.timer_val = TIME_LIMIT
        self._update_timer()

    def _update_timer(self):
        app = self.master
        t = app.timer_val
        self.lbl_timer.config(text=str(t))
        color = SUCCESS if t > 8 else WARNING if t > 4 else DANGER
        extent = int(360 * (t / TIME_LIMIT))
        self.timer_canvas.itemconfig(self.arc, extent=extent, outline=color)
        self.lbl_timer.config(fg=color)
        if t > 0:
            app.timer_val -= 1
            app.timer_job = self.after(1000, self._update_timer)
        else:
            self._time_out()

    def _time_out(self):
        app = self.master
        if app.answered:
            return
        app.answered = True
        q = app.questions[app.current]
        for btn in self.opt_btns:
            btn.config(state="disabled")
        self.opt_btns[q["ans"]].config(bg=SUCCESS, fg=WHITE)
        self.lbl_feedback.config(
            text=f"⏱ Time's up!  Correct: {q['opts'][q['ans']]}",
            fg=WARNING)
        self.btn_next.pack(fill="x", padx=30, pady=(14, 0))

    def answer(self, idx):
        app = self.master
        if app.answered:
            return
        app.answered = True
        app.stop_timer()
        q = app.questions[app.current]
        for btn in self.opt_btns:
            btn.config(state="disabled")
        if idx == q["ans"]:
            self.opt_btns[idx].config(bg=SUCCESS, fg=WHITE)
            app.score += 100
            app.correct += 1
            self.lbl_feedback.config(text="✓  Correct!  +100 points", fg=SUCCESS)
        else:
            self.opt_btns[idx].config(bg=DANGER, fg=WHITE)
            self.opt_btns[q["ans"]].config(bg=SUCCESS, fg=WHITE)
            self.lbl_feedback.config(
                text=f"✗  Wrong!  Correct: {q['opts'][q['ans']]}", fg=DANGER)
        self.lbl_score.config(text=f"Score: {app.score}")
        self.btn_next.pack(fill="x", padx=30, pady=(14, 0))

    def next_question(self):
        app = self.master
        app.current += 1
        if app.current >= len(app.questions):
            app.show("ResultScreen")
        else:
            self.load_question()

# ── Result Screen ──────────────────────────────────────────────────────────────
class ResultScreen(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg=BG)
        self._build()

    def _build(self):
        self.lbl_icon  = tk.Label(self, text="🏆", font=("Segoe UI", 52), bg=BG)
        self.lbl_title = tk.Label(self, text="", font=("Segoe UI", 24, "bold"),
                                  bg=BG, fg=ACCENT2)
        self.lbl_sub   = tk.Label(self, text="", font=("Segoe UI", 13),
                                  bg=BG, fg=MUTED)
        for w in (self.lbl_icon, self.lbl_title, self.lbl_sub):
            w.pack(pady=4)

        # Stats grid
        self.stats_frame = tk.Frame(self, bg=BG)
        self.stats_frame.pack(padx=50, pady=24, fill="x")
        self.stat_labels = {}
        pairs = [("Score", "score"), ("Accuracy", "accuracy"),
                 ("Correct", "correct"), ("Time", "time")]
        for col, (label, key) in enumerate(pairs):
            cell = tk.Frame(self.stats_frame, bg=SURFACE, padx=16, pady=12)
            cell.grid(row=0, column=col, padx=5, sticky="ew")
            val_lbl = tk.Label(cell, text="—", font=("Segoe UI", 20, "bold"),
                               bg=SURFACE, fg=WHITE)
            val_lbl.pack()
            tk.Label(cell, text=label, font=("Segoe UI", 10),
                     bg=SURFACE, fg=MUTED).pack()
            self.stat_labels[key] = val_lbl
        for c in range(4):
            self.stats_frame.columnconfigure(c, weight=1)

        # Breakdown
        self.breakdown = tk.Frame(self, bg=SURFACE)
        self.breakdown.pack(fill="x", padx=50, pady=(0, 20))

        # Buttons
        btn_row = tk.Frame(self, bg=BG)
        btn_row.pack(padx=50, fill="x")
        tk.Button(btn_row, text="↺ Retry", font=("Segoe UI", 13),
                  bg=CARD, fg=TEXT, relief="flat", cursor="hand2",
                  pady=10, command=self.master.start_quiz
                  ).pack(side="left", expand=True, fill="x", padx=(0, 5))
        tk.Button(btn_row, text="⌂ Home", font=("Segoe UI", 13, "bold"),
                  bg=ACCENT, fg=WHITE, relief="flat", cursor="hand2",
                  pady=10, command=lambda: self.master.show("HomeScreen")
                  ).pack(side="left", expand=True, fill="x", padx=(5, 0))

    def on_show(self):
        app = self.master
        total    = len(app.questions)
        pct      = app.correct / total if total else 0
        elapsed  = int(time.time() - (app.start_time or time.time()))
        mins, secs = divmod(elapsed, 60)

        self.lbl_icon.config(text="🏆" if pct >= 0.8 else "🎉" if pct >= 0.5 else "📚")
        self.lbl_title.config(text="Excellent!" if pct >= 0.8 else "Good job!" if pct >= 0.5 else "Keep going!")
        self.lbl_sub.config(text=f"{app.category.get()} · {app.difficulty.get()} · {total} questions")

        self.stat_labels["score"].config(text=str(app.score))
        self.stat_labels["accuracy"].config(text=f"{int(pct*100)}%")
        self.stat_labels["correct"].config(text=f"{app.correct}/{total}")
        self.stat_labels["time"].config(text=f"{mins}:{secs:02d}")

        # Per-question breakdown
        for w in self.breakdown.winfo_children():
            w.destroy()
        tk.Label(self.breakdown, text="Question breakdown",
                 font=("Segoe UI", 11, "bold"), bg=SURFACE, fg=MUTED
                 ).pack(anchor="w", padx=12, pady=(10, 4))
        for i, q in enumerate(app.questions):
            row = tk.Frame(self.breakdown, bg=SURFACE)
            row.pack(fill="x", padx=12, pady=2)
            correct_flag = app.correct  # we'll use stored per-q data if we add it later
            tk.Label(row, text=f"Q{i+1}. {q['q'][:55]}{'…' if len(q['q'])>55 else ''}",
                     font=("Segoe UI", 10), bg=SURFACE, fg=TEXT, anchor="w"
                     ).pack(side="left", expand=True, fill="x")

# ── Run ────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = QuizApp()
    app.mainloop()
