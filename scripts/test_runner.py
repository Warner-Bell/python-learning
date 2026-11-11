#!/usr/bin/env python3
"""
🧪 AUTOMATED TEST RUNNER
========================

Run this to test your exercise solutions and get instant feedback!
Usage: python scripts/test_runner.py [lesson_number]

Examples:
  python scripts/test_runner.py          # Test all lessons
  python scripts/test_runner.py 1        # Test only lesson 1
  python scripts/test_runner.py 1-5      # Test lessons 1 through 5

A lesson is "complete" when its exercises/exercises_NN.py file runs without
errors AND no scaffold markers ("YOUR CODE HERE" / "TODO") remain in the source.
"""

import sys
import os
import importlib.util
from io import StringIO
import contextlib

from progress_common import exercise_path, exercise_markers, TOTAL_LESSONS

class Colors:
    """ANSI color codes for pretty output"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_banner():
    """Print test runner banner"""
    print("\n" + "="*60)
    print(f"{Colors.CYAN}{Colors.BOLD}🧪 PYTHON LEARNING TEST RUNNER{Colors.RESET}")
    print("="*60 + "\n")

def load_module(filepath):
    """Load a Python file as a module"""
    try:
        spec = importlib.util.spec_from_file_location("module", filepath)
        module = importlib.util.module_from_spec(spec)
        
        # Capture output
        output = StringIO()
        with contextlib.redirect_stdout(output):
            spec.loader.exec_module(module)
        
        return True, output.getvalue()
    except Exception as e:
        return False, str(e)

def test_lesson(lesson_num):
    """Test a specific lesson's exercises"""
    exercise_file = exercise_path(lesson_num)
    
    if not os.path.exists(exercise_file):
        return None, f"Exercise file not found: {os.path.relpath(exercise_file)}"
    
    print(f"{Colors.BLUE}Testing Lesson {lesson_num:02d}...{Colors.RESET}")
    
    success, output = load_module(exercise_file)
    
    if success:
        # Check for common issues
        issues = []
        
        # Scaffold markers live in the SOURCE (comments), so inspect the file,
        # not the captured output.
        remaining = exercise_markers(lesson_num)
        if remaining:
            issues.append(f"{remaining} 'YOUR CODE HERE' / 'TODO' marker(s) still in the file - exercises not completed")
        
        if "NameError" in output:
            issues.append("NameError detected - undefined variables")
        
        if "SyntaxError" in output:
            issues.append("SyntaxError detected - check your syntax")
        
        if issues:
            print(f"{Colors.YELLOW}⚠️  Partial completion detected:{Colors.RESET}")
            for issue in issues:
                print(f"   - {issue}")
            return "partial", issues
        else:
            print(f"{Colors.GREEN}✅ All exercises appear complete!{Colors.RESET}")
            return "complete", []
    else:
        print(f"{Colors.RED}❌ Errors found:{Colors.RESET}")
        print(f"   {output}")
        return "error", [output]

def run_tests(lesson_range=None):
    """Run tests for specified lessons"""
    print_banner()
    
    if lesson_range is None:
        # Test all lessons
        lessons = range(1, TOTAL_LESSONS + 1)
        print(f"{Colors.CYAN}Testing all lessons (1-{TOTAL_LESSONS})...{Colors.RESET}\n")
    elif isinstance(lesson_range, int):
        # Test single lesson
        lessons = [lesson_range]
        print(f"{Colors.CYAN}Testing lesson {lesson_range}...{Colors.RESET}\n")
    else:
        # Test range
        start, end = lesson_range
        lessons = range(start, end + 1)
        print(f"{Colors.CYAN}Testing lessons {start}-{end}...{Colors.RESET}\n")
    
    results = {
        "complete": [],
        "partial": [],
        "error": [],
        "not_found": []
    }
    
    for lesson_num in lessons:
        status, details = test_lesson(lesson_num)
        
        if status is None:
            results["not_found"].append(lesson_num)
        else:
            results[status].append(lesson_num)
        
        print()  # Blank line between lessons
    
    # Print summary
    print("="*60)
    print(f"{Colors.BOLD}📊 TEST SUMMARY{Colors.RESET}")
    print("="*60)
    
    total = len(lessons)
    complete = len(results["complete"])
    partial = len(results["partial"])
    errors = len(results["error"])
    not_found = len(results["not_found"])
    
    if complete > 0:
        print(f"{Colors.GREEN}✅ Complete: {complete}/{total}{Colors.RESET}")
        for lesson in results["complete"]:
            print(f"   Lesson {lesson:02d}")
    
    if partial > 0:
        print(f"\n{Colors.YELLOW}⚠️  Partial: {partial}/{total}{Colors.RESET}")
        for lesson in results["partial"]:
            print(f"   Lesson {lesson:02d}")
    
    if errors > 0:
        print(f"\n{Colors.RED}❌ Errors: {errors}/{total}{Colors.RESET}")
        for lesson in results["error"]:
            print(f"   Lesson {lesson:02d}")
    
    if not_found > 0:
        print(f"\n{Colors.MAGENTA}📝 Not Started: {not_found}/{total}{Colors.RESET}")
        for lesson in results["not_found"]:
            print(f"   Lesson {lesson:02d}")
    
    # Calculate score
    score = (complete * 100 + partial * 50) / (total * 100) * 100
    
    print(f"\n{Colors.BOLD}Overall Score: {score:.1f}%{Colors.RESET}")
    
    if score == 100:
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 PERFECT SCORE! You're a Python Master!{Colors.RESET}")
    elif score >= 80:
        print(f"\n{Colors.GREEN}🌟 Excellent work! Keep it up!{Colors.RESET}")
    elif score >= 60:
        print(f"\n{Colors.YELLOW}👍 Good progress! Keep going!{Colors.RESET}")
    elif score >= 40:
        print(f"\n{Colors.YELLOW}📚 You're learning! Don't give up!{Colors.RESET}")
    else:
        print(f"\n{Colors.CYAN}🌱 Just getting started! You've got this!{Colors.RESET}")
    
    print("\n" + "="*60)
    print(f"{Colors.CYAN}💡 Tip: Run 'python solutions/solutions_XX.py' to see answers{Colors.RESET}")
    print("="*60 + "\n")

def main():
    """Main function"""
    if len(sys.argv) == 1:
        # No arguments - test all
        run_tests()
    elif len(sys.argv) == 2:
        arg = sys.argv[1]
        
        if '-' in arg:
            # Range specified
            try:
                start, end = map(int, arg.split('-'))
                run_tests((start, end))
            except ValueError:
                print(f"{Colors.RED}Invalid range format. Use: python scripts/test_runner.py 1-5{Colors.RESET}")
        else:
            # Single lesson
            try:
                lesson_num = int(arg)
                if 1 <= lesson_num <= 10:
                    run_tests(lesson_num)
                else:
                    print(f"{Colors.RED}Lesson number must be between 1 and 10{Colors.RESET}")
            except ValueError:
                print(f"{Colors.RED}Invalid lesson number. Use: python scripts/test_runner.py 1{Colors.RESET}")
    else:
        print(f"{Colors.YELLOW}Usage:{Colors.RESET}")
        print("  python scripts/test_runner.py          # Test all lessons")
        print("  python scripts/test_runner.py 1        # Test lesson 1")
        print("  python scripts/test_runner.py 1-5      # Test lessons 1-5")

if __name__ == "__main__":
    main()
