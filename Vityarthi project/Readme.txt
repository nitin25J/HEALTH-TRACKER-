NAME-NITIN SHARMA 

RGNO-25BAI11122

AI/ML



This Advanced Habit Tracker helps users build consistency in their health, study, and personal habits through a rich console-based interface. Unlike basic trackers, it supports habit categorization, difficulty levels, daily notes, flexible date logging, comprehensive statistics (including current and best streaks, 7-day and 30-day completion rates), and identifies the "weakest habits" to help users focus their improvement efforts.

Key Innovation:
The program combines real-world app features inspired by popular habit trackers like Habitify and Loop Habit Tracker with a beginner-friendly Python object-oriented design, using JSON for persistent data storage.

✨ Features
Categorized Habits: Assign habits to categories like Health, Study, or Personal, with difficulty levels such as easy, medium, or hard.

Daily Notes: Add context to your daily habit logs (e.g., "Felt tired today").

Flexible Logging: Log habit completion for any date, not just the current day.

Advanced Analytics:

Track current and best streaks.

Monitor 7-day, 30-day, and overall completion percentages.

Automatically identify the weakest habit based on recent completion.

Persistent Storage: All data is saved and loaded from a JSON file, ensuring progress is retained between sessions.

Professional UI: User-friendly emoji-enhanced menus and well-formatted reports for an engaging experience.

🛠️ Technologies Used
Technology	         Purpose
Python 3.8+	         Core programming language using OOP
datetime	         Date calculations and streak tracking
json	                 Data persistence
Exception Handling 	 File I/O robustness and input validation
🚀 Quick Start 
Save the code as habit_tracker.py.

Run it using python habit_tracker.py.

Your data automatically saves to habits.json.

Example first run:

Add a new habit like "Drink Water" (category: health, difficulty: easy).

Log your progress for today, adding a note such as "8 glasses".

View your current streak for “Drink Water,” e.g., 1 day.

📋 Sample Detailed Report
Habit: Drink Water (Goal: 8 glasses) [health/easy]
Current Streak: 5 days | Best Streak: 7 days
7-day Completion: 85.7% | 30-day Completion: 76.5% | Overall Completion: 82.3%
🧠 Design Decisions
OOP Structure: The Habit class encapsulates habit attributes, while Habit Tracker handles all logic and data management, ensuring clear separation of concerns.

JSON Storage: Chosen for readability and ease of use, allowing manual debugging without external tools.

Log Structure: Uses nested dictionaries where each habit’s daily log includes both completion status and optional notes to enable richer analytics.

Streak Algorithm: Efficient backward traversal from the current date quickly computes current streaks.

Error Handling: Includes robust file reading/writing, and input validation to avoid crashes.

🔮 Future Enhancements (Optional Ideas)
Graphical User Interface (GUI) via Tkinter or a web app using Flask.

Data visualization with libraries like matplotlib.

Reminders by email or SMS.

Habit templates for quick creation.

Exporting reports to PDF or CSV formats.

📚 Academic Contributions
This project demonstrates:

Modular design with clear classes and user interface logic.

Relevance to real-world applications by implementing features found in popular habit tracking apps.

Algorithmic problem-solving in streak calculations and statistical reporting.

Thoughtful user experience with interactive menus, error notifications, and detailed progress information.


modular_habit_tracker/
    habit.py
    habit_tracker.py
    main.py

