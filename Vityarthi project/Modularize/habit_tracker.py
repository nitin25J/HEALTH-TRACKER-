"""Core HabitTracker class with all analytics and data management."""
from habit import Habit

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
        today = datetime.date.today()
        logs = self.logs.get(name, {})
        done = 0
        total = 0
        for i in range(numDays):
            checkDay = today - datetime.timedelta(days=i)
            if checkDay.isoformat() in logs:
                if logs[checkDay.isoformat()]["done"]:
                    done += 1
            total += 1
        return (done / total) * 100 if total > 0 else 0
    
    def getBestStreak(self, name):
        """Find the longest streak ever recorded for this habit."""
        logs = self.logs.get(name, {})
        if not logs:
            return 0
        
        dates = sorted([datetime.date.fromisoformat(date) for date in logs.keys()])
        max_streak = 0
        current_streak = 0
        
        for i in range(len(dates)):
            if i > 0 and dates[i] != dates[i-1] + datetime.timedelta(days=1):
                current_streak = 0
            if logs[dates[i].isoformat()]["done"]:
                current_streak += 1
                max_streak = max(max_streak, current_streak)
            else:
                current_streak = 0
        return max_streak
    
    def getOverallCompletion(self, name):
        """Calculate overall completion percentage since first log."""
        logs = self.logs.get(name, {})
        if not logs:
            return 0
        done_count = sum(1 for log in logs.values() if log["done"])
        return (done_count / len(logs)) * 100
    
    def getWeakestHabit(self):
        """Find habit with lowest 7-day completion percentage."""
        if not self.habits:
            return None
        weakest = min(self.habits.keys(), 
                     key=lambda h: self.getCompletionPercent(h, 7))
        return weakest
    
    def saveToFile(self, filename):
        """Save all habits and logs to JSON file."""
        import json
        habitData = {}
        for name, habit in self.habits.items():
            habitData[name] = {
                "target": habit.target,
                "category": habit.category,
                "difficulty": habit.difficulty
            }
        saveData = {"habits": habitData, "logs": self.logs}
        with open(filename, "w") as f:
            json.dump(saveData, f, indent=2)
    
    def loadFromFile(self, filename):
        """Load habits and logs from JSON file."""
        import json
        try:
            with open(filename, "r") as f:
                data = json.load(f)
            
            for name, habit_info in data["habits"].items():
                habit = Habit(name, habit_info["target"], 
                            habit_info["category"], habit_info["difficulty"])
                self.habits[name] = habit
            self.logs = data.get("logs", {})
        except FileNotFoundError:
            pass
        except:
            print("Warning: Could not load data file completely.")
