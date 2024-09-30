# 🐍 Terminal Wordle: Logic-First Edition

![Python](https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)
![CS Concepts](https://img.shields.io/badge/Focus-Algorithms_%26_Logic-orange?style=for-the-badge)

A robust, terminal-based reconstruction of the viral game **Wordle**, developed to demonstrate fundamental algorithmic logic.

**The Catch:** This project was built under strict constraints to forbid high-level string methods, requiring manual implementation of character mapping, frequency analysis, and search logic.

---

## 🧠 The "Hard Mode" Constraints

To prove a deep understanding of data structures and control flow, this program **does not use** standard Python string conveniences. All text processing is handled via iterative loops and list manipulation.

| Feature             | Standard Method (Banned 🚫) | My Implementation (Used ✅)                         |
| :------------------ | :-------------------------- | :-------------------------------------------------- |
| **Case Handling**   | `str.upper()`               | Custom mapping against parallel ASCII-style arrays. |
| **Counting**        | `str.count()`               | Iterative frequency counters and index tracking.    |
| **Searching**       | `str.find()` / `in`         | Nested loops to verify character existence.         |
| **String Building** | `str.join()`                | Manual concatenation loops.                         |

---

## 🎮 Game Modes & Features

### 1. Single Player (Random) 🤖

The system selects a pseudorandom word from an internal library of 50+ common 5-letter words (e.g., `HONEY`, `GHOST`, `QUITE`).

### 2. PvP (Pass-and-Play) 👥

Challenge a friend! One player inputs a secret word (hidden from view), and the second player attempts to guess it.

### 3. Dynamic Difficulty ⚙️

You aren't stuck with 6 guesses. At the start of the game, you can input your own difficulty level (e.g., try to win in 3 guesses for a challenge, or 10 for practice).

### 4. Helper Tools 🆘

Type `ALPHABET` at any point during the game to see a dynamic list of letters you haven't tried yet.

---

## 🧩 How to Read the Clues

Since this runs in a standard terminal, color codes are replaced by logic symbols:

- **`[LETTER]`** (e.g., **A**): The letter is correct and in the right position.
- **`!`**: The letter exists in the word, but is in the wrong position.
- **`?`**: The letter is not in the word at all.
- **`-`**: Unguessed slot.

**Example:**
Target Word: **HELLO**
Guess: **H E L P S**
Output: **H E L ? ?**

---

## 🛠️ Code Highlight: Manual Normalization

A snippet of the logic used to handle case insensitivity without built-in methods:

```python
def case_insensitivity(x):
    # Mapping lowercase inputs to uppercase using parallel lists
    upper_alpha = ['A', 'B', 'C', ... 'Z']
    lower_alpha = ['a', 'b', 'c', ... 'z']

    # Iterative linear search and swap
    for letter in x:
        # Logic to find matching index and replace...
```
