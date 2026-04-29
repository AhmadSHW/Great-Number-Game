# Great Number Game 🎮

A fun, interactive web-based guessing game built with the **Flask** framework. This project demonstrates the effective use of **Server-side Sessions** to manage game states, track user progress, and handle logic between multiple HTTP requests.

---

## 🚀 Features

* **Dynamic Number Generation:** The server picks a secret random number between 1 and 100 upon the first visit.
* **Session Management:** Utilizes Flask Sessions to securely store the target number and user history without needing a database.
* **Real-time Feedback:** Provides visual cues (Red/Green/Black boxes) to guide the player:
    * 🔴 **Too Low / Too High:** Encourages the user to adjust their guess.
    * 🟢 **Winner State:** Displays the correct number and the total attempts taken.
    * ⚫ **Game Over:** Challenges the user with a "Sensei" limit of 5 attempts.
* **Input Validation:** Ensures users submit numbers within the valid range (1-100).
* **Reset Capability:** Allows users to clear their session and start a fresh game at any time.

---

## 🛠️ Tech Stack

* **Backend:** Python 3.x, Flask
* **Frontend:** HTML5, CSS3, Jinja2 Templating
* **State Management:** Client-side Cookies / Flask Session

---

## 🥋 Challenge Levels Achieved

- [x] **Basic Functionality:** Core guessing logic and session storage.
- [x] **Ninja Bonus:** Tracking and displaying the number of attempts.
- [x] **Sensei Bonus:** Implementing a hard limit of 5 attempts with a unique "Lose" state.

---

## 👨‍💻 Author

**Ahmad** *Aspiring Full Stack Developer* GitHub: [@AhmadSHW](https://github.com/AhmadSHW)