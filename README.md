## Snake\_Game 🐍

This is a classic **Snake Game** implemented in **Python** using the **`curses`** library for a terminal-based interface.

The goal is to navigate the snake to eat food (represented by $\Diamond$) while avoiding the borders and running into its own tail. The game features adjustable difficulty and a local high-score system.

-----

## 🚀 Getting Started

### Prerequisites

You need **Python 3.x** installed on your system. Since this is a terminal-based game using `curses`, it is primarily designed to run on **Linux** and **macOS** systems.

> **Note for Windows Users:** The standard Python distribution for Windows does not include the `curses` module. You may be able to run this using a compatibility layer like **Cygwin** or by installing a third-party `curses` library (like `windows-curses`).

### Installation and Setup

1.  **Clone the Repository:**

    ```bash
    git clone https://github.com/TurzimmGit/Snake_Game.git
    cd Snake_Game
    ```

2.  **Ensure `curses` is available:**
    If you're on a system where `curses` is not a standard module, you may need to install it.

      * *For Windows (using a compatible environment):*
        ```bash
        pip install windows-curses
        ```

-----

## 🕹️ How to Play

### Running the Game

Execute the main script from your terminal:

```bash
python snake2.py
```

### Difficulty Selection

Upon starting, you will be prompted to select a difficulty level (1-5), which determines the game speed:

| Option | Difficulty | Game Speed (Timeout in ms) |
| :----: | :--------- | :------------------------- |
| **1** | Bebê       | 1000                       |
| **2** | Fácil      | 500                        |
| **3** | Médio      | 150                        |
| **4** | Difícil    | 90                         |
| **5** | Impossível | 35                         |

### Controls

Use the **Arrow Keys** to change the snake's direction:

  * **$\uparrow$ (Up Arrow)**: Move up
  * **$\downarrow$ (Down Arrow)**: Move down
  * **$\leftarrow$ (Left Arrow)**: Move left
  * **$\rightarrow$ (Right Arrow)**: Move right

-----

## ✨ Features

  * **Terminal Interface:** Uses the `curses` library for a responsive terminal gameplay experience.
  * **Adjustable Difficulty:** Five distinct speed settings to challenge players of all skill levels.
  * **Local High Score:** Saves your best score in a file named **`highscore.txt`** to keep track of your performance.
  * **Classic Gameplay:** Includes all core mechanics: boundary collision, self-collision, and fruit consumption to grow the snake.

-----

## 🔧 Project Structure

  * `snake2.py`: The main Python script containing all the game logic and functions.
  * `highscore.txt`: (Created after the first game) Stores the current high score.

-----

## 🤝 Contribution

Feel free to **fork** this repository, open **issues**, or submit **pull requests** if you have suggestions for improvements or bug fixes\!

-----

## 📧 Contact

If you have any questions or comments, you can reach out to the repository owner:

  * **GitHub:** [TurzimmGit](https://github.com/TurzimmGit)
