# 🎯 QuizMaster

A Python quiz game with 4 categories, 3 difficulty levels, and a 15-second timer per question.

## 📁 Files
| File | Purpose |
|------|---------|
| `app.py` | Streamlit web app (deploy this) |
| `quiz_game.py` | Original desktop version (tkinter) |
| `requirements.txt` | Python dependencies |

## 🚀 Deploy on Streamlit Cloud (Free)
1. Push these files to your GitHub repo
2. Go to https://share.streamlit.io
3. Sign in with GitHub
4. Click **New app**
5. Select your repo → set Main file to `app.py`
6. Click **Deploy**

## 💻 Run Locally
```bash
pip install streamlit
streamlit run app.py
```

## 🎮 Features
- 4 categories: Science, History, Sports, Tech
- 3 difficulty levels: Easy, Medium, Hard
- 15-second countdown timer per question
- Score tracking (+100 per correct answer)
- Results screen with accuracy and time taken
