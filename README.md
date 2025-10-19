# Real-Time Ping Pong Game - Python & Pygame

A modular, step-by-step developed real-time Ping Pong game using Python and Pygame. This project was implemented as part of the "Vibe Coding" lab, covering tasks from refining ball collision to adding sounds and replay options.

---

## 📁 File Structure
```bash
ping-pong_Task1/              # Initial collision refinement
├── main.py                   # Entry point of the game
├── requirements.txt          # Python dependencies
├── README.md
└── game/
    ├── game_engine.py        # Core game logic
    ├── paddle.py             # Paddle class (player & AI)
    └── ball.py               # Ball class and collision logic

ping-pong_Task2/              # Added Game Over logic
├── main.py
├── requirements.txt
├── README.md
└── game/
    ├── game_engine.py
    ├── paddle.py
    └── ball.py

ping-pong_Task3/              # Added replay menu
├── main.py
├── requirements.txt
├── README.md
└── game/
    ├── game_engine.py
    ├── paddle.py
    └── ball.py

ping-pong_Task4_Final/        # Final version with all tasks + sounds
├── main.py
├── requirements.txt
├── README.md
├── game/
│   ├── game_engine.py
│   ├── paddle.py
│   └── ball.py
└── sounds/                   # Sound effects
    ├── paddle_hit.wav
    ├── wall_bounce.wav
    └── score.wav
```
---

## 🛠 Tasks Implemented

### **Task 1: Refine Ball Collision**
- **Problem:** Ball passes through paddles at high speed.
- **Solution:** Predictive collision handling ensures accurate bouncing, with dynamic bounce angles based on hit position.

### **Task 2: Implement Game Over Condition**
- **Problem:** The game runs endlessly without a winner.
- **Solution:** Added a Game Over when a player reaches a maximum score (`Best of X`). Displays “Player Wins!” or “AI Wins!” for 2-3 seconds and resets the game.

### **Task 3: Add Replay Option**
- **Problem:** After Game Over, the game stops.
- **Solution:** Replay menu allows the player to select match type:
  - `1`: Best of 3
  - `2`: Best of 5
  - `3`: Best of 7
  - `ESC`: Exit  
  Scores and ball are reset when a new match starts.

### **Task 4: Add Sound Feedback**
- **Problem:** The game has no sound effects.
- **Solution:** Added sound effects for:
  - Paddle hit → `paddle_hit.wav`
  - Wall bounce → `wall_bounce.wav`
  - Scoring → `score.wav`  
  Sound is played using `pygame.mixer.Sound()` and triggered in the game logic.

---

## 🎮 Game Controls

- **Player Paddle:**  
  - `W` → Move up  
  - `S` → Move down
- **Quit Game:** Close the window or press `ESC` during the replay menu.

---

## ⚙️ Prerequisites

- Python 3.10+  
- Pygame 2.6.1+  

Install dependencies using:

```bash
pip install -r requirements.txt
```

🚀 How to Run the Game

1. Clone the repository:
```
git clone https://github.com/nithya-1385/ping-pong.git
cd ping-pong/ping-pong_Task4_Final
```
2. Ensure all .wav files are in game/sounds/:
paddle_hit.wav, wall_bounce.wav, score.wav

3. Run the game:
```bash
python main.py
```
Play and enjoy!
When the game ends, the replay menu will appear automatically.

✅ Notes
1. The game is modular: each task is implemented in a separate folder for step-by-step development.
2. Ball velocity and angle are dynamically adjusted for more realistic gameplay.
3. Sound files must be 16-bit PCM WAV format for compatibility with Pygame.

📌 Developed by
Name: Nithya Prashaanthi. R
SRN: PES1UG23CS406


