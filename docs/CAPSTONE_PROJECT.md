# 🎮 CAPSTONE PROJECT: Personal Task Manager

## 🎯 Mission Briefing

Congratulations, Python Warrior! You've mastered the fundamentals. Now it's time to prove your skills by building a **real, functional application** that combines everything you've learned.

**Your Mission:** Build a Personal Task Manager that helps users organize their daily tasks, track progress, and stay productive!

---

## 🏆 Project Requirements

### Core Features (Required - 100 points)

1. **Task Creation** (20 points)
   - Add new tasks with title, description, priority, and due date
   - Validate input data
   - Assign unique IDs to tasks

2. **Task Management** (20 points)
   - View all tasks
   - Mark tasks as complete
   - Delete tasks
   - Edit existing tasks

3. **Data Persistence** (20 points)
   - Save tasks to JSON file
   - Load tasks on startup
   - Handle file errors gracefully

4. **Task Filtering** (20 points)
   - Filter by status (complete/incomplete)
   - Filter by priority (high/medium/low)
   - Search tasks by keyword

5. **Statistics Dashboard** (20 points)
   - Total tasks count
   - Completed vs incomplete
   - Tasks by priority
   - Productivity score

### Bonus Features (Extra Credit - 50 points)

6. **Categories/Tags** (10 points)
   - Organize tasks by category
   - Filter by category

7. **Due Date Reminders** (10 points)
   - Show overdue tasks
   - Show tasks due today
   - Show upcoming tasks

8. **Export Functionality** (10 points)
   - Export tasks to CSV
   - Generate task report

9. **User Interface** (10 points)
   - Colorful console output
   - Menu-driven interface
   - Clear formatting

10. **Data Backup** (10 points)
    - Auto-backup feature
    - Restore from backup

---

## 📋 Technical Specifications

### Data Structure

```python
task = {
    "id": 1,
    "title": "Learn Python",
    "description": "Complete all 10 lessons",
    "priority": "high",  # high, medium, low
    "status": "incomplete",  # complete, incomplete
    "created_date": "2025-11-07",
    "due_date": "2025-11-14",
    "category": "Learning"
}
```

### File Structure

```
capstone/
├── task_manager.py      # Main application
├── tasks.json           # Data storage
├── tasks_backup.json    # Backup file
└── README.md            # Your documentation
```

---

## 🎯 Implementation Guide

### Phase 1: Setup (Day 1)

```python
# task_manager.py starter template

import json
import datetime
from typing import List, Dict

class TaskManager:
    def __init__(self):
        self.tasks = []
        self.filename = "tasks.json"
        self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from JSON file"""
        # TODO: Implement file loading with error handling
        pass
    
    def save_tasks(self):
        """Save tasks to JSON file"""
        # TODO: Implement file saving
        pass
    
    def add_task(self, title, description, priority, due_date, category="General"):
        """Add a new task"""
        # TODO: Create task dictionary
        # TODO: Generate unique ID
        # TODO: Add to tasks list
        # TODO: Save to file
        pass
    
    def view_tasks(self):
        """Display all tasks"""
        # TODO: Loop through tasks and print formatted
        pass
    
    def complete_task(self, task_id):
        """Mark task as complete"""
        # TODO: Find task by ID
        # TODO: Update status
        # TODO: Save changes
        pass
    
    def delete_task(self, task_id):
        """Delete a task"""
        # TODO: Remove task from list
        # TODO: Save changes
        pass
    
    def get_statistics(self):
        """Calculate and display statistics"""
        # TODO: Count total, complete, incomplete
        # TODO: Group by priority
        # TODO: Calculate productivity score
        pass

def main():
    """Main application loop"""
    manager = TaskManager()
    
    while True:
        print("\n" + "="*50)
        print("🎯 PERSONAL TASK MANAGER")
        print("="*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. View Statistics")
        print("6. Exit")
        print("="*50)
        
        choice = input("\nEnter your choice (1-6): ")
        
        # TODO: Implement menu logic
        
if __name__ == "__main__":
    main()
```

### Phase 2: Core Features (Days 2-3)

**Step 1:** Implement `add_task()`
- Create task dictionary with all fields
- Generate unique ID (use len(tasks) + 1 or timestamp)
- Append to tasks list
- Call save_tasks()

**Step 2:** Implement `view_tasks()`
- Loop through all tasks
- Print formatted output
- Show task number, title, priority, status

**Step 3:** Implement `complete_task()`
- Find task by ID
- Update status to "complete"
- Save changes

**Step 4:** Implement file operations
- `load_tasks()`: Read JSON, handle FileNotFoundError
- `save_tasks()`: Write JSON with indent=2

### Phase 3: Advanced Features (Days 4-5)

**Filtering:**
```python
def filter_by_status(self, status):
    return [task for task in self.tasks if task["status"] == status]

def filter_by_priority(self, priority):
    return [task for task in self.tasks if task["priority"] == priority]

def search_tasks(self, keyword):
    return [task for task in self.tasks 
            if keyword.lower() in task["title"].lower() 
            or keyword.lower() in task["description"].lower()]
```

**Statistics:**
```python
def get_statistics(self):
    total = len(self.tasks)
    complete = len([t for t in self.tasks if t["status"] == "complete"])
    incomplete = total - complete
    
    high_priority = len([t for t in self.tasks if t["priority"] == "high"])
    
    productivity = (complete / total * 100) if total > 0 else 0
    
    print(f"\n📊 STATISTICS")
    print(f"Total Tasks: {total}")
    print(f"Completed: {complete}")
    print(f"Incomplete: {incomplete}")
    print(f"High Priority: {high_priority}")
    print(f"Productivity: {productivity:.1f}%")
```

### Phase 4: Polish & Testing (Day 6)

- Add input validation
- Improve error messages
- Add colors (optional: use colorama library)
- Test all features
- Write documentation

---

## ✅ Testing Checklist

Test each feature thoroughly:

- [ ] Can add tasks with all fields
- [ ] Tasks persist after restart
- [ ] Can view all tasks
- [ ] Can complete tasks
- [ ] Can delete tasks
- [ ] Statistics calculate correctly
- [ ] Handles invalid input gracefully
- [ ] File errors handled properly
- [ ] Search works correctly
- [ ] Filters work correctly

---

## 🎨 Example Output

```
==================================================
🎯 PERSONAL TASK MANAGER
==================================================
1. Add Task
2. View All Tasks
3. Complete Task
4. Delete Task
5. View Statistics
6. Exit
==================================================

Enter your choice (1-6): 2

📋 YOUR TASKS
==================================================
[1] ⭐ HIGH - Learn Python
    Status: ✅ Complete
    Due: 2025-11-14
    Category: Learning

[2] ⭐ MEDIUM - Buy groceries
    Status: ⏳ Incomplete
    Due: 2025-11-08
    Category: Personal

[3] ⭐ LOW - Call dentist
    Status: ⏳ Incomplete
    Due: 2025-11-10
    Category: Health
==================================================
Total: 3 tasks | Complete: 1 | Incomplete: 2
```

---

## 🏆 Grading Rubric

| Category | Points | Criteria |
|----------|--------|----------|
| Functionality | 40 | All core features work correctly |
| Code Quality | 20 | Clean, readable, well-commented code |
| Error Handling | 15 | Graceful handling of errors |
| User Experience | 15 | Clear interface, good formatting |
| Documentation | 10 | README with instructions |
| **Bonus Features** | +50 | Extra credit for bonus features |

**Total Possible:** 150 points

---

## 💡 Tips for Success

1. **Start Simple** - Get basic features working first
2. **Test Often** - Test after each feature
3. **Use Functions** - Break code into small functions
4. **Handle Errors** - Use try-except everywhere
5. **Save Frequently** - Don't lose your work!
6. **Ask for Help** - Stuck? Review the lessons!

---

## 🎓 Learning Objectives

By completing this project, you'll demonstrate mastery of:

- ✅ Variables and data types
- ✅ Functions and code organization
- ✅ Lists and dictionaries
- ✅ Loops and conditionals
- ✅ File operations (JSON)
- ✅ Error handling
- ✅ String manipulation
- ✅ Problem-solving skills

---

## 🚀 Extension Ideas

Want to go further? Try these challenges:

1. **Web Interface** - Learn Flask and create web version
2. **Database** - Use SQLite instead of JSON
3. **Multi-user** - Support multiple users
4. **Mobile App** - Learn Kivy for mobile version
5. **Cloud Sync** - Sync tasks to cloud storage
6. **AI Features** - Use AI to suggest task priorities

---

## 📝 Submission

When you're done:

1. Test all features thoroughly
2. Write a README.md explaining how to use your app
3. Add comments to your code
4. Create a demo video (optional)
5. Share with others and get feedback!

---

**🎊 Congratulations on reaching the capstone project!**

This is where theory meets practice. Take your time, experiment, and most importantly - have fun building something real!

**Remember:** The best way to learn is by doing. Don't aim for perfection on the first try. Build, test, break, fix, and improve!

**Good luck, Python Master! 🐍👑**
