import streamlit as st
import time
import random

# ── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(page_title="QuizMaster", page_icon="🎯", layout="centered")

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  body { background-color: #1a1a2e; }
  .stApp { background-color: #1a1a2e; }
  div[data-testid="stAppViewContainer"] { background-color: #1a1a2e; }

  h1, h2, h3 { color: #a78bfa !important; }
  p, label, .stMarkdown { color: #f0f0f8 !important; }

  div[data-testid="stButton"] > button {
    background-color: #7c6fcd;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.5rem 1.5rem;
    font-size: 16px;
    font-weight: bold;
    width: 100%;
    transition: background 0.2s;
  }
  div[data-testid="stButton"] > button:hover {
    background-color: #534AB7;
    color: white;
  }

  .correct-box {
    background-color: #14532d;
    border: 2px solid #22c55e;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 6px 0;
    color: #86efac;
    font-size: 16px;
    font-weight: 600;
  }
  .wrong-box {
    background-color: #450a0a;
    border: 2px solid #ef4444;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 6px 0;
    color: #fca5a5;
    font-size: 16px;
    font-weight: 600;
  }
  .neutral-box {
    background-color: #0f3460;
    border: 1px solid #374151;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 6px 0;
    color: #f0f0f8;
    font-size: 16px;
  }
  .question-box {
    background-color: #16213e;
    border-radius: 14px;
    padding: 20px 24px;
    margin: 16px 0;
    color: #f0f0f8;
    font-size: 18px;
    font-weight: 600;
    line-height: 1.5;
  }
  .stat-box {
    background-color: #16213e;
    border-radius: 12px;
    padding: 16px;
    text-align: center;
    color: #f0f0f8;
  }
  .stat-val { font-size: 26px; font-weight: 700; color: #a78bfa; }
  .stat-lbl { font-size: 12px; color: #9ca3af; margin-top: 4px; }

  .timer-green { color: #22c55e; font-size: 28px; font-weight: 800; }
  .timer-yellow { color: #f59e0b; font-size: 28px; font-weight: 800; }
  .timer-red { color: #ef4444; font-size: 28px; font-weight: 800; }

  .stProgress > div > div { background-color: #7c6fcd !important; }
  div[data-testid="stSelectbox"] select { background-color: #16213e; color: #f0f0f8; }
</style>
""", unsafe_allow_html=True)

# ── Question Bank ──────────────────────────────────────────────────────────────
QUESTIONS = {
    "🔬 Science": {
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
    "📜 History": {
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
    "⚽ Sports": {
        "Easy": [
            {"q": "How many players are on a basketball team on court?", "opts": ["4", "5", "6", "7"], "ans": 1},
            {"q": "In which sport do you use a shuttlecock?", "opts": ["Tennis", "Squash", "Badminton", "Volleyball"], "ans": 2},
            {"q": "How many minutes in a standard football match?", "opts": ["80", "90", "100", "110"], "ans": 1},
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
    "💻 Tech": {
        "Easy": [
            {"q": "What does CPU stand for?", "opts": ["Central Processing Unit", "Computer Personal Unit", "Central Program Unit", "Core Processing Unit"], "ans": 0},
            {"q": "What does 'www' stand for?", "opts": ["World Wide Web", "World Web Wire", "Wide World Web", "Web World Wide"], "ans": 0},
            {"q": "Which company made the first iPhone?", "opts": ["Samsung", "Google", "Apple", "Nokia"], "ans": 2},
            {"q": "What does 'HTML' stand for?", "opts": ["HyperText Markup Language", "High Tech Modern Language", "HyperText Modern Links", "HyperText Machine Learning"], "ans": 0},
            {"q": "What language is known as the 'language of the web'?", "opts": ["Python", "Java", "JavaScript", "C++"], "ans": 2},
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

TIME_LIMIT = 15

# ── Session State Init ─────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "screen": "home",
        "questions": [],
        "current": 0,
        "score": 0,
        "correct": 0,
        "answered": False,
        "selected": None,
        "start_time": None,
        "q_start_time": None,
        "category": "🔬 Science",
        "difficulty": "Easy",
        "results": [],
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ── Helpers ────────────────────────────────────────────────────────────────────
def start_quiz():
    cat = st.session_state.category
    diff = st.session_state.difficulty
    pool = QUESTIONS[cat][diff]
    st.session_state.questions = random.sample(pool, len(pool))
    st.session_state.current = 0
    st.session_state.score = 0
    st.session_state.correct = 0
    st.session_state.answered = False
    st.session_state.selected = None
    st.session_state.start_time = time.time()
    st.session_state.q_start_time = time.time()
    st.session_state.results = []
    st.session_state.screen = "quiz"

def submit_answer(idx):
    if st.session_state.answered:
        return
    st.session_state.answered = True
    st.session_state.selected = idx
    q = st.session_state.questions[st.session_state.current]
    if idx == q["ans"]:
        st.session_state.score += 100
        st.session_state.correct += 1
        st.session_state.results.append("correct")
    else:
        st.session_state.results.append("wrong")

def next_question():
    st.session_state.current += 1
    st.session_state.answered = False
    st.session_state.selected = None
    st.session_state.q_start_time = time.time()
    if st.session_state.current >= len(st.session_state.questions):
        st.session_state.screen = "result"

def go_home():
    st.session_state.screen = "home"

# ── HOME SCREEN ────────────────────────────────────────────────────────────────
if st.session_state.screen == "home":
    st.markdown("<h1 style='text-align:center; font-size:42px;'>🎯 QuizMaster</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:#9ca3af; font-size:16px;'>Test your knowledge across topics</p>", unsafe_allow_html=True)
    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Select Category**")
        category = st.radio("category", list(QUESTIONS.keys()), label_visibility="collapsed")
        st.session_state.category = category

    with col2:
        st.markdown("**Select Difficulty**")
        difficulty = st.radio("difficulty", ["Easy", "Medium", "Hard"], label_visibility="collapsed")
        st.session_state.difficulty = difficulty

    st.markdown("---")
    st.markdown("""
    <div style='display:flex; gap:16px; justify-content:center; margin-bottom:20px;'>
      <div class='stat-box' style='flex:1; background:#16213e; border-radius:12px; padding:16px; text-align:center;'>
        <div class='stat-val'>20</div><div class='stat-lbl'>Questions</div>
      </div>
      <div class='stat-box' style='flex:1; background:#16213e; border-radius:12px; padding:16px; text-align:center;'>
        <div class='stat-val'>15s</div><div class='stat-lbl'>Per Question</div>
      </div>
      <div class='stat-box' style='flex:1; background:#16213e; border-radius:12px; padding:16px; text-align:center;'>
        <div class='stat-val'>+100</div><div class='stat-lbl'>Per Correct</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("▶  Start Quiz", use_container_width=True):
        start_quiz()
        st.rerun()

# ── QUIZ SCREEN ────────────────────────────────────────────────────────────────
elif st.session_state.screen == "quiz":
    questions = st.session_state.questions
    current = st.session_state.current
    total = len(questions)
    q = questions[current]

    # Header row
    col_quit, col_info = st.columns([1, 2])
    with col_quit:
        if st.button("← Quit"):
            go_home()
            st.rerun()
    with col_info:
        st.markdown(f"<p style='text-align:right; color:#a78bfa; font-weight:700; margin:0;'>Q {current+1} / {total} &nbsp;|&nbsp; Score: {st.session_state.score}</p>", unsafe_allow_html=True)

    # Progress bar
    st.progress((current + 1) / total)

    # Timer
    elapsed = time.time() - st.session_state.q_start_time if st.session_state.q_start_time else 0
    remaining = max(0, TIME_LIMIT - int(elapsed))
    if remaining > 8:
        timer_class = "timer-green"
    elif remaining > 4:
        timer_class = "timer-yellow"
    else:
        timer_class = "timer-red"
    st.markdown(f"<p style='text-align:center;'><span class='{timer_class}'>⏱ {remaining}s</span></p>", unsafe_allow_html=True)

    # Auto timeout
    timed_out = (not st.session_state.answered) and (remaining == 0)
    if timed_out:
        st.session_state.answered = True
        st.session_state.selected = -1
        st.session_state.results.append("timeout")

    # Question
    st.markdown(f"<div class='question-box'>{q['q']}</div>", unsafe_allow_html=True)

    # Options
    letters = ["A", "B", "C", "D"]
    answered = st.session_state.answered
    selected = st.session_state.selected

    if not answered:
        for i, opt in enumerate(q["opts"]):
            if st.button(f"{letters[i]}.  {opt}", key=f"opt_{i}", use_container_width=True):
                submit_answer(i)
                st.rerun()
    else:
        for i, opt in enumerate(q["opts"]):
            if i == q["ans"]:
                st.markdown(f"<div class='correct-box'>✓  {letters[i]}.  {opt}</div>", unsafe_allow_html=True)
            elif i == selected:
                st.markdown(f"<div class='wrong-box'>✗  {letters[i]}.  {opt}</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div class='neutral-box'>{letters[i]}.  {opt}</div>", unsafe_allow_html=True)

        # Feedback
        if selected == q["ans"]:
            st.success("✓ Correct! +100 points")
        elif selected == -1:
            st.warning(f"⏱ Time's up! Correct answer: {q['opts'][q['ans']]}")
        else:
            st.error(f"✗ Wrong! Correct answer: {q['opts'][q['ans']]}")

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Next →", use_container_width=True):
            next_question()
            st.rerun()

    # Auto-refresh for timer (only when not answered)
    if not answered:
        time.sleep(1)
        st.rerun()

# ── RESULT SCREEN ──────────────────────────────────────────────────────────────
elif st.session_state.screen == "result":
    total = len(st.session_state.questions)
    correct = st.session_state.correct
    score = st.session_state.score
    pct = correct / total if total else 0
    elapsed = int(time.time() - st.session_state.start_time)
    mins, secs = divmod(elapsed, 60)

    icon = "🏆" if pct >= 0.8 else "🎉" if pct >= 0.5 else "📚"
    title = "Excellent!" if pct >= 0.8 else "Good job!" if pct >= 0.5 else "Keep practicing!"

    st.markdown(f"<h1 style='text-align:center; font-size:52px;'>{icon}</h1>", unsafe_allow_html=True)
    st.markdown(f"<h2 style='text-align:center;'>{title}</h2>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align:center; color:#9ca3af;'>{st.session_state.category} · {st.session_state.difficulty}</p>", unsafe_allow_html=True)
    st.markdown("---")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>{score}</div><div class='stat-lbl'>Score</div></div>", unsafe_allow_html=True)
    with c2:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>{int(pct*100)}%</div><div class='stat-lbl'>Accuracy</div></div>", unsafe_allow_html=True)
    with c3:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>{correct}/{total}</div><div class='stat-lbl'>Correct</div></div>", unsafe_allow_html=True)
    with c4:
        st.markdown(f"<div class='stat-box'><div class='stat-val'>{mins}:{secs:02d}</div><div class='stat-lbl'>Time</div></div>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Question breakdown**")
    results = st.session_state.results
    for i, (q, res) in enumerate(zip(st.session_state.questions, results)):
        icon_r = "✅" if res == "correct" else "⏱️" if res == "timeout" else "❌"
        st.markdown(f"{icon_r} **Q{i+1}:** {q['q'][:70]}{'…' if len(q['q'])>70 else ''}")

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("↺ Retry", use_container_width=True):
            start_quiz()
            st.rerun()
    with col2:
        if st.button("⌂ Home", use_container_width=True):
            go_home()
            st.rerun()
