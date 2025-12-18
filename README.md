# 📚 Personalized Study & Productivity Planner Bot

A **rule-based desktop application** built using **Python and Tkinter** that helps students plan effective study sessions based on structured decision logic — without using AI, ML, or external APIs.

## 🔍 Project Overview

The **Personalized Study & Productivity Planner Bot** generates a customized study plan by analyzing:

* Subject priorities
* Available study time (in hours)
* Energy level
* Mood state

Using deterministic, rule-based logic, the application recommends:

* Which subject to start with
* Study intensity (light, moderate, difficult)
* Optimal study duration
* Break suggestions
* Motivational messages

The project focuses on **clean architecture, logical decision-making, and user-centric GUI design**.


## ✨ Key Features

* 100% **rule-based decision system** (no AI/ML)
* Clean and interactive **Tkinter GUI**
* Dynamic UI theme based on energy & mood
* Scrollable output area for better readability
* Break timer with notifications
* Save generated study plans locally
* Defensive input validation and error handling
* Modular and beginner-friendly code structure



## 🛠 Tech Stack

* **Language:** Python
* **GUI:** Tkinter
* **Logic:** Rule-based (deterministic conditions)
* **Storage:** Local text file saving

## ▶️ How to Run

1. Clone the repository:

   ```bash
   git clone <your-repo-link>
   ```

2. Navigate to the project folder:

   ```bash
   cd personalized_study_bot
   ```

3. Run the application:

   ```bash
   python main.py
   ```

> **Note:** Requires Python 3.x. No external libraries needed.

## 🧠 Rule-Based Logic (Brief)

* **High energy + relaxed mood** → Difficult topics, longer sessions
* **Medium energy** → Moderate topics, balanced duration
* **Low energy or stressed mood** → Light revision, shorter sessions, frequent breaks

All decisions are made using **predefined conditional rules**, ensuring transparency and predictability.

## 📌 Example Input

```
Subjects: Math:High, Physics:Medium, English:Low
Time: 2 hours
Energy: Medium
Mood: Relaxed
```

### Example Output

* Suggested Subject: Math
* Study Focus: Moderate topics
* Duration: 1 hour 20 minutes
* Break Suggestion: 5–10 minutes
* Motivation message displayed

---

## 🚀 Future Enhancements

* Pomodoro session cycles
* Progress tracking & streak counter
* Export study plans as PDF
* Weekly planner view
* Optional AI-based personalization (future scope)
* 
## 🎯 Learning Outcomes

* Designing rule-based decision systems
* Building modular Python applications
* Developing user-friendly Tkinter interfaces
* Handling real-world input edge cases
* Applying UX thinking to desktop tools


## 📄 License

This project is for **learning and academic purposes**.

