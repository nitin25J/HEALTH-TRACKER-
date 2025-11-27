import datetime
import json

class Habit:
    """Represents a single habit with name, goal, category, and difficulty level."""
    def __init__(self, name, target, category, difficulty):
        self.name = name
        self.target = target
        self.category = category
        self.difficulty = difficulty
    
    def __str__(self):
        return f"Habit: {self.name} (Goal: {self.target}) [{self.category}/{self.difficulty}]"

class HabitTracker:
    """Main tracker class that manages habits, logs with notes, and generates reports."""
    def __init__(self):
        self.habits = {}
        self.logs = {}
    
    def addHabit(self, habit):
        """Add new habit and initialize its log dictionary."""
        self.habits[habit.name] = habit
        if habit.name not in self.logs:
            self.logs[habit.name] = {}
    
    def logHabit(self, name, date, done, note=""):
        """Log habit completion for any date with optional note."""
        if name in self.logs:
            self.logs[name][date.isoformat()] = {"done": done, "note": note}
    
    def getStreak(self, name):
        """Calculate current streak (consecutive days done from today backwards)."""
        today = datetime.date.today()
        streak = 0
        logs = self.logs.get(name, {})
        currentDay = today
        while logs.get(currentDay.isoformat(), {}).get("done", False):
            streak += 1
            currentDay -= datetime.timedelta(days=1)
        return streak
    
    def getCompletionPercent(self, name, numDays):
        """Calculate completion percentage for last N days."""
        today = datetime.date
