# 🗼 Tower of Hanoi Game

A classic **Tower of Hanoi** puzzle game built with **Python (Flask)** — featuring a realistic wooden design, smooth flying disk animations, and full mobile/touch support.

🎮 **[Play Live](https://tower-of-honai-game.onrender.com/)** — hosted free on Render

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎚️ **5 Difficulty Levels** | Easy (3 disks) → Master (7 disks) |
| ✈️ **Fly Animation** | Disks lift off, fly across, and drop on the target tower |
| 🪵 **Realistic Design** | Wooden rods, carved bases, and glossy 3D disks |
| 📱 **Mobile Friendly** | Touch controls — works great on phones and tablets |
| ⏱ **Live Timer** | Track how fast you solve it |
| 🔢 **Move Counter** | See your moves vs. the optimal solution |
| 🏆 **Best Score** | Saves your personal best for each difficulty |
| 👤 **Player Name** | Your name is saved in the browser |

---

## 🎮 How to Play

1. The goal: move **all disks** from Tower A to Tower C
2. Tap/click a tower to pick up its **top disk**
3. Tap another tower to drop it
4. **Rules:**
   - ❌ You can only move **one disk at a time**
   - ❌ A **bigger disk can never sit on a smaller disk**
5. Win by stacking all disks on Tower C!

> 🧠 Minimum moves: **2ⁿ − 1** (3 disks = 7 moves, 7 disks = 127 moves!)

---

## 🛠️ Tech Stack

- **Backend:** Python + Flask
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **Hosting:** Render.com
- **Version Control:** Git + GitHub

---

## 💻 Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/bhatfaizan471-png/Tower_Of_Honai_game.git
cd Tower_Of_Honai_game

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py

# 4. Open in browser
http://127.0.0.1:5000
```

---

## 📁 Project Structure

```
Tower_Of_Honai_game/
├── app.py               # Flask server
├── requirements.txt     # Dependencies
└── templates/
    └── index.html       # Game (HTML + CSS + JS)
```

---

## 🚀 Deployment (Render)

| Setting | Value |
|---|---|
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |
| Instance | Free |

---

## 📜 License

This project is open source — free to use and modify.

---

⭐ If you like this project, give it a star on GitHub!
