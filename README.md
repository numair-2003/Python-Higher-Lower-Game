# 📈 Higher or Lower Game

A fun command-line Higher or Lower game programmed in Python. Compare the Instagram follower counts (in millions) of popular celebrities and brands, and guess who has more followers and try to obtain the highest score possible.

## 📌 Overview

This project implements a fully playable Higher or Lower game in pure Python (no external packages needed). It demonstrates:

- Importing and printing multi-line ASCII art from a separate module (`art.py`)
- Working with a large dataset of real Instagram accounts stored in `game_data.py`
- Random selection of accounts using Python’s `random.choice()`
- Score tracking using a global variable and helper functions
- Continuous gameplay that continues as long as the player guesses correctly
- Clean separation of concerns through well-documented helper functions

## 🔗 Quick Links

| Resource                  | Link                                                                 | Description                                      |
|---------------------------|----------------------------------------------------------------------|--------------------------------------------------|
| **GitHub Repository**     | https://github.com/numair-2003/Python-Higher-Lower-Game              | Full source code, README, and project files      |
| **Replit**                | https://replit.com/@numair1919/Python-Higher-Lower-Game              | Run the Higher or Lower Game instantly in the browser |
| **Official Higher Lower** | https://www.higherlowergame.com/                                     | Play the original Higher Lower game online       |
| **ASCII Art Source**      | https://ascii.co.uk/art                                              | Website used for searching and selecting game logos |

## ✨ Key Features

- 📊 Compare real Instagram accounts (celebrities, brands, sports clubs, etc.)
- 🎯 Guess which one has more followers (A or B)
- 🏆 Running score that increases with every correct answer
- 🔄 Continuous play — the correct account becomes the new comparison point
- 🎨 Bold ASCII art logo and “VS” graphic
- 🧠 Clean, well-documented, beginner-friendly code

## 📜 How to Play (Rules)

The goal is simple: keep guessing correctly which of two Instagram accounts has more followers.

### Basic Rules
1. The game shows you two random accounts labelled **A** and **B**.
2. You must decide who has **more Instagram followers**.
3. Type `A` or `B` and press Enter.
4. If you guess correctly:
   - Your score increases by 1
   - The correct account becomes the new **Account A**
   - A new random Account B is chosen
   - The game continues
5. If you guess incorrectly, the game ends and your final score is displayed.
6. Try to obtain the highest score possible!

> 📚 **Want to practice?**  
> - Play the original game online: [Higher Lower Game](https://www.higherlowergame.com/)   
> - ASCII Art Source: [ascii.co.uk/art](https://ascii.co.uk/art)

## 🧠 Skills & Concepts Learned

This project is excellent for practicing core Python concepts:

- **Docstrings** — Every function includes a clear docstring explaining its purpose.
- **Random Module** — Accounts are selected randomly using `random.choice()`.
- **Working with Lists of Dictionaries** — The entire game data is stored as a list of dictionaries in `game_data.py`.
- **Global Variables** — `current_score` is tracked and updated across function calls.
- **Modular Programming** — Logo and data are cleanly separated into their own files (`art.py` and `game_data.py`).
- **Raw Strings** — Multi-line ASCII art is stored using raw strings (`r""" ... """`).
- **f-strings** — Modern and readable string formatting for displaying account details and scores.
- **Control Flow** — Combination of `while` loops and `if/elif/else` statements drives the continuous gameplay.
- **User Input Handling** — Player guesses are captured and converted to uppercase for consistency.

## 💻 Example Run (Sample Console Output)

> **Note:** The ASCII logo from `art.py` is printed at the start and after every round.

```text
    __  ___       __             
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /    
/_/ ///_/\__, /_/ /_/\___/_/     
   / /  /____/_      _____  _____
  / /   / __ \ | /| / / _ \/ ___/
 / /___/ /_/ / |/ |/ /  __/ /    
/_____/\____/|__/|__/\___/_/     

Compare A: Instagram, a Social media platform, from United States.

 _    __    
| |  / /____
| | / / ___/
| |/ (__  ) 
|___/____(_)

Against B: Cristiano Ronaldo, a Footballer, from Portugal.
Who has more followers? Type 'A' or 'B': A

You're right! Current score: 1.

Compare A: Cristiano Ronaldo, a Footballer, from Portugal.
...
```

## 🖼️ ASCII Art Logo

The bold “Higher Lower” logo and the “VS” graphic are stored in `art.py` as raw strings. They were selected from **[ascii.co.uk/art](https://ascii.co.uk/art)** and are displayed at the start of the game and after every round to keep the interface clean and engaging.

## 📁 Project Structure

```
Python-Higher-Lower-Game/
├── art.py                  # ASCII logo and VS graphic (raw strings)
├── game_data.py            # Dataset of Instagram accounts (list of dictionaries)
├── main.py                 # Main game logic
├── README.md
└── .git/                   # After running git init
```

## 🚀 How to Run the Project

### ▶️ Locally (Windows / macOS / Linux)

1. Open a terminal / Command Prompt / PowerShell
2. Navigate to your project folder
3. Run the program:
   ```bash
   python main.py
   ```
4. Follow the on-screen instructions:
   - Read the two accounts (A and B)
   - Type `A` or `B` to guess who has more followers
   - Keep guessing correctly to increase your score

### 🌐 On Replit (Easiest for sharing / quick testing)

**Best Method: Import from GitHub**

1. Go to [https://replit.com](https://replit.com) and log in
2. Click **+ Create Repl** → choose **Import from GitHub**
3. Paste your repo URL:  
   `https://github.com/numair-2003/Python-Higher-Lower-Game`
4. Click **Import**
5. Once the files appear, press the big green **Run** ▶️ button

**Alternative (Manual)**:
1. Create a new **Python** Repl
2. Drag & drop `art.py`, `game_data.py` and `main.py` into the file explorer
3. Click **Run**

## 📤 Pushing Your Project to GitHub

### Step 1: Create the Repository on GitHub

1. Go to [https://github.com/new](https://github.com/new)
2. Fill in:
   - **Repository name**: `Python-Higher-Lower-Game`
   - **Description** 
   - Visibility: **Public**
   - **Important**: Leave **"Add a README file"** turned **OFF**
3. Click **Create repository**

### Step 2: Push from Your Local Machine

Open a terminal in your project folder and run:

```bash
# Initialize git (only needed once)
git init

# Stage all files
git add .

# Create first commit
git commit -m "Initial commit: Higher or Lower Game with Instagram follower comparison and ASCII art"

# Connect to your GitHub repo
git remote add origin https://github.com/numair-2003/Python-Higher-Lower-Game.git

# Rename branch to main and push
git branch -M main
git push -u origin main
```

## 🤝 Ideas for Future Improvements

- Add a high-score system that saves the best score to a file
- Show the actual follower counts after each round for learning
- Add colour to the terminal using `colorama` or `rich`
- Add a “Play Again” option after the game ends
- Make the game data more dynamic (e.g. load from an API)
- Convert to a GUI version with `tkinter` or `customtkinter`

## 📜 License

This project is released under the **MIT License** — feel free to use, modify, and share!

**Made with ❤️ and lots of Python** by [numair-2003](https://github.com/numair-2003)