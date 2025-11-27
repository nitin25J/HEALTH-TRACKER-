"""User interface and main program entry point."""
from habit_tracker import HabitTracker
import datetime

def main():
    tracker = HabitTracker()
    tracker.loadFromFile("habits.json")
    
    while True:
        print("\n" + "="*50)
        print("         ADVANCED HABIT TRACKER v2.0")
        print("="*50)
        print("1. Add New Habit (with Category & Difficulty)")
        print("2. Log Progress (Any Date + Notes)")
        print("3. View Current Streaks")
        print("4. Last 7 Days Statistics")
        print("5. Detailed Monthly Report")
        print("6. Find Weakest Habit")
        print("7. Save & Exit")
        
        choice = input("\nSelect option (1-7): ").strip()
        
        if choice == "1":
            print("\n--- Add New Habit ---")
            habitName = input("Habit name: ").strip()
            if habitName in tracker.habits:
                print("Habit already exists!")
                continue
            habitGoal = input("Goal/Target: ").strip()
            category = input("Category (health/study/personal/other): ").strip().lower()
            difficulty = input("Difficulty (easy/medium/hard): ").strip().lower()
            from habit import Habit
            newHabit = Habit(habitName, habitGoal, category, difficulty)
            tracker.addHabit(newHabit)
            print(f"✅ {newHabit} added successfully!")
        
        elif choice == "2":
            print("\n--- Log Progress ---")
            habitName = input("Which habit? ").strip()
            if habitName not in tracker.habits:
                print("❌ Habit not found. Add it first!")
                continue
            
            useToday = input("Use today (t) or custom date (d)? ").strip().lower()
            if useToday == "t":
                logDate = datetime.date.today()
            else:
                dateStr = input("Enter date (YYYY-MM-DD): ").strip()
                try:
                    logDate = datetime.date.fromisoformat(dateStr)
                except ValueError:
                    print("❌ Invalid date format!")
                    continue
            
            didIt = input("Completed? (y/n): ").strip().lower()
            done = didIt == "y"
            note = input("Note (optional, press Enter to skip): ").strip()
            
            tracker.logHabit(habitName, logDate, done, note)
            status = "✅ DONE" if done else "❌ MISSED"
            print(f"{status} - {habitName} logged for {logDate} {f'(Note: {note})' if note else ''}")
        
        elif choice == "3":
            if not tracker.habits:
                print("No habits added yet!")
            else:
                print("\n📊 CURRENT STREAKS:")
                print("-" * 40)
                for habitName in tracker.habits:
                    streak = tracker.getStreak(habitName)
                    print(f"🔥 {habitName}: {streak} days")
        
        elif choice == "4":
            if not tracker.habits:
                print("No habits to show!")
            else:
                print("\n📈 LAST 7 DAYS COMPLETION:")
                print("-" * 40)
                for habitName in tracker.habits:
                    pct = tracker.getCompletionPercent(habitName, 7)
                    print(f"📊 {habitName}: {pct:.1f}%")
        
        elif choice == "5":
            if not tracker.habits:
                print("No habits for report!")
            else:
                print("\n📋 DETAILED MONTHLY REPORT:")
                print("=" * 60)
                for habitName in tracker.habits:
                    habit = tracker.habits[habitName]
                    current = tracker.getStreak(habitName)
                    week7 = tracker.getCompletionPercent(habitName, 7)
                    week4 = tracker.getCompletionPercent(habitName, 30)
                    best = tracker.getBestStreak(habitName)
                    overall = tracker.getOverallCompletion(habitName)
                    print(f"{habit}")
                    print(f"  Current: {current}d | Best: {best}d | 7d: {week7:.1f}% | 30d: {week4:.1f}% | Overall: {overall:.1f}%")
                    print()
        
        elif choice == "6":
            weakest = tracker.getWeakestHabit()
            if weakest:
                pct = tracker.getCompletionPercent(weakest, 7)
                print(f"\n⚠️  WEAKEST HABIT: {weakest} ({pct:.1f}% last 7 days)")
                print("Focus on this one for improvement!")
            else:
                print("No data to analyze yet.")
        
        elif choice == "7":
            tracker.saveToFile("habits.json")
            print("\n💾 All data saved! Goodbye! 👋")
            break
        
        else:
            print("❌ Invalid option! Choose 1-7.")

if __name__ == "__main__":
    main()
