# 🎯 Number Guessing Game with Score

An interactive Number Guessing Game built with **Python** and **Streamlit**, featuring multiple difficulty levels, input validation, helpful hints, and a cumulative scoring system.

Players try to guess a randomly generated number within a limited number of attempts. The fewer attempts they need, the more points they earn!


## 🌐 Live Demo

Play the game here:

👉 https://number-guessing-game-with-score.streamlit.app/

## 💻 Source Code

GitHub Repository:

https://github.com/nusratjahan-qbit/number-guessing-game-with-score


## 🚀 Features

- **Three Difficulty Levels:** Choose between Easy, Medium, and Hard.
- **Random Number Generation:** A new secret number is generated for every round.
- **Interactive Gameplay:** Submit guesses through a user-friendly web interface.
- **Helpful Hints:** Get feedback indicating whether your guess is too high or too low.
- **Attempt Tracking:** Monitor the number of guesses used in each round.
- **Scoring System:** Earn more points by guessing correctly in fewer attempts.
- **Cumulative Scoring:** Your points accumulate across multiple rounds during the game session.
- **Input Validation:** Handles invalid inputs and keeps guesses within the allowed range.
- **Game Summary:** View your total score and rounds played.
- **Play Again:** Start another round without losing your accumulated points.

## 🎮 Difficulty Levels

| Level | Number Range | Maximum Attempts |
|---|---:|---:|
| Easy | 1–10 | 4 |
| Medium | 1–20 | 5 |
| Hard | 1–50 | 6 |

## 🏆 Scoring System

Points are awarded according to the number of attempts used to guess the correct number.

**Scoring Formula:**

`Points = (Maximum Attempts - Attempts Used + 1) × 10`

### Example: Easy Mode

| Result | Points |
|---|---:|
| Correct on 1st attempt | 40 |
| Correct on 2nd attempt | 30 |
| Correct on 3rd attempt | 20 |
| Correct on 4th attempt | 10 |
| Unsuccessful round | 0 |

Points earned in each successful round are added to the cumulative score. The score remains available during the current application session and resets when the score is reset or the session ends.

## 🛠️ Technologies Used

- **Python 3** – Core programming language.
- **Streamlit** – Web application interface.
- **Random Module** – Generates secret numbers.

## 📁 Project Structure

```text
Number_Guessing_Game_With_Score/
│
├── app.py                    # Streamlit web application
├── number_guessing_game.py   # Python terminal version
├── requirements.txt          # Project dependencies
└── README.md                 # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/YOUR-REPOSITORY-NAME.git
```

### 2. Navigate to the Project Folder

```bash
cd Number_Guessing_Game_With_Score
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
python -m streamlit run app.py
```

The application will open in your default web browser.

## 💻 Run the Python Terminal Version

You can also play the original command-line version directly:

```bash
python number_guessing_game.py
```

## 📌 Learning Objectives

This project demonstrates practical Python programming concepts, including:

- Functions and modular programming
- Conditional statements
- `for` and `while` loops
- Dictionaries and tuples
- Random number generation
- Exception handling (`try` and `except`)
- Input validation
- Return values and function parameters
- Cumulative score calculation
- Streamlit session state management

## 🔮 Future Improvements

- Persistent score storage using JSON or a database.
- Player names and personalized profiles.
- Leaderboard to track top scores.
- Game statistics and performance history.
- Enhanced user interface and animations.

## 👩‍💻 Author

**Nusrat Jahan**

GitHub: [@nusratjahan-qbit](https://github.com/nusratjahan-qbit)

---

⭐ If you find this project interesting, feel free to explore the code and try the game!

**Built with Python and Streamlit.**