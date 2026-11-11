#!/usr/bin/env python3
"""
🎮 PROGRESS CHECKER
===================

Run this script to see your learning progress and stats!
Usage: python scripts/check_progress.py

A lesson counts as completed once its exercises/exercises_NN.py file has no
"YOUR CODE HERE" / "TODO" scaffold markers left. Points are estimated from the
740 lesson points; the capstone project adds a further 150 (890 total).
"""

import os
import glob
from datetime import datetime

from progress_common import (
    LESSONS_DIR, EXERCISES_DIR, SOLUTIONS_DIR,
    TOTAL_LESSONS, LESSON_POINTS, CAPSTONE_POINTS, TOTAL_POINTS,
    completed_lessons, estimated_lesson_points,
)

def print_banner():
    """Print a cool banner"""
    print("\n" + "="*60)
    print("🎮 PYTHON LEARNING PROGRESS CHECKER")
    print("="*60)

def check_lesson_files():
    """Check which lesson files exist"""
    lesson_count = len(glob.glob(os.path.join(LESSONS_DIR, "lesson_*.py")))
    exercise_count = len(glob.glob(os.path.join(EXERCISES_DIR, "exercises_*.py")))
    solution_count = len(glob.glob(os.path.join(SOLUTIONS_DIR, "solutions_*.py")))
    
    return lesson_count, exercise_count, solution_count

def calculate_completion():
    """Calculate completion percentage from finished exercise files"""
    completed = len(completed_lessons())
    completion = (completed / TOTAL_LESSONS) * 100
    
    return completion, completed, TOTAL_LESSONS

def get_level(points):
    """Determine level based on points"""
    if points >= 800:
        return "Python Master 👑", 7
    elif points >= 650:
        return "Expert ⭐", 6
    elif points >= 500:
        return "Advanced 🚀", 5
    elif points >= 330:
        return "Intermediate 💻", 4
    elif points >= 200:
        return "Apprentice 🔧", 3
    elif points >= 100:
        return "Novice 📚", 2
    else:
        return "Beginner 🌱", 1

def display_stats():
    """Display learning statistics"""
    print_banner()
    
    # Check files
    lesson_count, exercise_count, solution_count = check_lesson_files()
    
    print(f"\n📊 YOUR LEARNING STATS")
    print("-" * 60)
    print(f"📖 Lessons Available: {lesson_count}/{TOTAL_LESSONS}")
    print(f"✏️  Exercises Available: {exercise_count}/{TOTAL_LESSONS}")
    print(f"✅ Solutions Available: {solution_count}/{TOTAL_LESSONS}")
    
    # Calculate completion
    completion, completed, total = calculate_completion()
    
    print(f"\n🎯 PROGRESS")
    print("-" * 60)
    print(f"Lessons Completed: {completed}/{total}")
    print(f"Completion: {completion:.1f}%")
    
    # Progress bar
    bar_length = 40
    filled = int(bar_length * completion / 100)
    bar = "█" * filled + "░" * (bar_length - filled)
    print(f"[{bar}] {completion:.1f}%")
    
    # Estimate points from completed lessons (the capstone is not auto-detected)
    estimated_points = estimated_lesson_points(completed)
    level_name, level_num = get_level(estimated_points)
    
    print(f"\n⭐ LEVEL & POINTS")
    print("-" * 60)
    print(f"Estimated Lesson Points: {estimated_points}/{LESSON_POINTS}")
    print(f"   (+{CAPSTONE_POINTS} for the capstone project = {TOTAL_POINTS} total)")
    print(f"Current Level: {level_num} - {level_name}")
    
    # Next milestone
    if estimated_points < 800:
        next_milestones = [
            (100, "Novice 📚"),
            (200, "Apprentice 🔧"),
            (330, "Intermediate 💻"),
            (500, "Advanced 🚀"),
            (650, "Expert ⭐"),
            (800, "Python Master 👑")
        ]
        
        for points, title in next_milestones:
            if estimated_points < points:
                needed = points - estimated_points
                print(f"\n🎯 Next Milestone: {title}")
                print(f"   Points needed: {needed}")
                break
    
    # Achievements
    print(f"\n🏆 ACHIEVEMENTS")
    print("-" * 60)
    
    achievements = []
    if completed >= 1:
        achievements.append("✅ First Steps - Completed first lesson")
    if completed >= 5:
        achievements.append("✅ Dedicated Student - Completed 5 lessons")
    if completed >= 10:
        achievements.append("✅ Python Master - Completed all lessons!")
    
    if achievements:
        for achievement in achievements:
            print(f"   {achievement}")
    else:
        print("   No achievements yet - start learning to unlock!")
    
    # Motivational message
    print(f"\n💪 KEEP GOING!")
    print("-" * 60)
    
    if completion == 0:
        print("   🌱 Every expert was once a beginner!")
        print("   Start with lessons/lesson_01.py and begin your journey!")
    elif completion < 50:
        print("   🚀 You're making great progress!")
        print("   Keep up the momentum!")
    elif completion < 100:
        print("   ⭐ You're so close to mastering Python!")
        print("   Finish strong!")
    else:
        print("   👑 Congratulations, Python Master!")
        print("   Ready for the capstone project?")
    
    # Quick tips
    print(f"\n💡 QUICK TIPS")
    print("-" * 60)
    print("   • Check docs/PROGRESS_TRACKER.md for detailed tracking")
    print("   • Use docs/CHEAT_SHEET.md as a quick reference")
    print("   • Try docs/CAPSTONE_PROJECT.md when ready")
    print("   • Practice daily for best results!")
    
    print("\n" + "="*60)
    print(f"Last checked: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60 + "\n")

def main():
    """Main function"""
    try:
        display_stats()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Make sure the lessons/, exercises/ and solutions/ folders are present.")

if __name__ == "__main__":
    main()
