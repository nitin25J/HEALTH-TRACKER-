"""Habit class representing a single habit with all properties."""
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
