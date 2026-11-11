"""
Shared helpers for the learning-suite scripts (test_runner, check_progress,
generate_certificate).

All paths are anchored to the repository root (the parent of this scripts/
directory), so the tools work no matter which directory you run them from.

Completion is measured from the EXERCISE files, not the solution files: an
exercise counts as complete once none of its scaffold markers
("YOUR CODE HERE" / "TODO") remain in the source.
"""

import os
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LESSONS_DIR = os.path.join(REPO_ROOT, "lessons")
EXERCISES_DIR = os.path.join(REPO_ROOT, "exercises")
SOLUTIONS_DIR = os.path.join(REPO_ROOT, "solutions")
CERTIFICATES_DIR = os.path.join(REPO_ROOT, "certificates")

TOTAL_LESSONS = 10
LESSON_POINTS = 740      # points available across the 10 lessons
CAPSTONE_POINTS = 150    # awarded by the capstone project (not auto-detected)
TOTAL_POINTS = LESSON_POINTS + CAPSTONE_POINTS  # 890

_MARKER = re.compile(r"YOUR CODE HERE|TODO")


def exercise_path(lesson_num):
    return os.path.join(EXERCISES_DIR, f"exercises_{lesson_num:02d}.py")


def exercise_markers(lesson_num):
    """Return the number of unfinished scaffold markers left in an exercise file,
    or None if the file does not exist."""
    path = exercise_path(lesson_num)
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return len(_MARKER.findall(f.read()))


def exercise_is_complete(lesson_num):
    markers = exercise_markers(lesson_num)
    return markers is not None and markers == 0


def completed_lessons():
    """List of lesson numbers whose exercise file has no scaffold markers left."""
    return [n for n in range(1, TOTAL_LESSONS + 1) if exercise_is_complete(n)]


def estimated_lesson_points(completed_count):
    return int(round(LESSON_POINTS * completed_count / TOTAL_LESSONS))
