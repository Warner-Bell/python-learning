# Python Learning Path

A self-contained, gamified Python course for beginners: 10 lesson/exercise/solution
triples, a capstone project, a 4-week project-based fast track, and three small tools that
measure your progress from the code you actually wrote. Standard library only. No accounts,
no installs beyond Python 3.

## Why it is built this way

Most beginner material separates reading from doing. Here every concept ships as three
runnable files that mirror how you learn a language for real:

| File | What it is for |
|------|----------------|
| `lessons/lesson_NN.py` | Run it. Read the comments. See the output. |
| `exercises/exercises_NN.py` | Scaffolded problems marked `# YOUR CODE HERE` and `TODO`. You replace the markers with code. |
| `solutions/solutions_NN.py` | A worked answer to compare against, with explanations. |

The gamification layer (points, seven levels, fifteen achievements) is deliberately cheap:
`scripts/check_progress.py` counts a lesson as done when its exercise file has no scaffold
markers left. No accounts, no database, nothing to sign up for. The point is motivation,
not measurement theater.

The `fast-track/` folder is the same material taught the other way around: pick a project
(a file organizer, a config manager, a utility module, an AWS resource reporter) and learn
each concept the moment the project needs it.

## Learning path

```mermaid
flowchart LR
    S[docs/START_HERE.md] --> L1[Lessons 01-05<br/>Beginner, 330 pts]
    L1 --> L2[Lessons 06-10<br/>Intermediate, 410 pts]
    L2 --> C[Capstone<br/>Task Manager, 150 pts]
    L1 -. optional .-> FT[fast-track/<br/>4 weeks, 4 projects]
    L2 -. check anytime .-> T[scripts/<br/>test_runner, check_progress, certificate]
```

### Beginner (Lessons 01-05, 330 points)
1. Variables and Data Types
2. Basic Operations and Math
3. Strings and Text Manipulation
4. Lists and Collections
5. Conditional Statements

### Intermediate (Lessons 06-10, 410 points)
6. Loops (for and while)
7. Functions
8. Error Handling (try/except)
9. Dictionaries and Data Structures
10. Working with Files (text, CSV, JSON, logging)

### Capstone (150 points)
Build a console Task Manager that uses everything above. See `docs/CAPSTONE_PROJECT.md`.

### Fast track (optional, 4 weeks)
Week 1 core syntax (file organizer), Week 2 dicts, files, JSON, errors, `requests` (config
manager), Week 3 comprehensions, modules, venv, packaging (utility module), Week 4 `boto3`
and `pandas` (AWS resource reporter). Start at `fast-track/README.md`. Week 4 makes live
calls to a real AWS account; read the cost and IAM notes at the top of
`fast-track/week-4/day-1.md` first.

Total available: 890 points (740 across the lessons, 150 for the capstone). Python Master
is 800 or more, so the capstone is part of the path to the top level.

## Setup and run

Requirements: Python 3.11 or newer; the latest release (3.14) is recommended. Python 3.10
and earlier have reached end of life (see python.org). Nothing else for lessons 01-10, the
capstone, and the tools, which use the standard library only. Fast-track weeks 2 and 4 install
`requests`, `boto3`, and `pandas` when they need them; current `pandas` needs Python 3.11 or newer.

```bash
git clone https://github.com/Tech-Star1/python-learning.git
cd python-learning

# 1. Run a lesson and read along
python lessons/lesson_01.py

# 2. Open exercises/exercises_01.py in your editor and replace the markers with code
# 3. Compare with the worked answer
python solutions/solutions_01.py
```

Lesson 06 pauses for keyboard input (that is the lesson). Lesson 10 writes a few
small files (`output.txt`, `people.csv`, `user.json`, `config.json`, and similar) into the
directory you run it from; they are gitignored.

### Tools

Run these from the repository root (they also work from any other directory).

```bash
python scripts/test_runner.py          # check every exercise file
python scripts/test_runner.py 3        # one lesson
python scripts/test_runner.py 1-5      # a range

python scripts/check_progress.py       # points, level, achievements

python scripts/generate_certificate.py # completion certificate, saved to certificates/
```

`test_runner.py` imports each exercise file, reports any exception, and counts the
`YOUR CODE HERE` / `TODO` markers still in the source. A lesson is complete when it runs
clean with zero markers. `check_progress.py` and `generate_certificate.py` use the same
rule. Details in `docs/TOOLS_GUIDE.md`.

## Repository layout

```
python-learning/
├── lessons/        lesson_01.py - lesson_10.py       run and read
├── exercises/      exercises_01.py - exercises_10.py  you write the code here
├── solutions/      solutions_01.py - solutions_10.py  worked answers
├── scripts/        test_runner.py, check_progress.py, generate_certificate.py
├── docs/           START_HERE, CHEAT_SHEET, PROGRESS_TRACKER, DAILY_CHALLENGES,
│                   CAPSTONE_PROJECT, TOOLS_GUIDE, TROUBLESHOOTING, SUITE_OVERVIEW,
│                   python-venv-commands
└── fast-track/     README + week-1 .. week-4 day files + reference/
```

## Tips that actually help

- Type the code. Do not paste it. Your hands learn the syntax before your head does.
- Break things on purpose. Change a value, rerun, read the error. Errors are the curriculum.
- 30 minutes a day beats three hours once a week.
- Stuck? `docs/TROUBLESHOOTING.md` covers the errors beginners hit most, and
  `docs/CHEAT_SHEET.md` is the quick reference.

## Status

Complete and runnable as a self-study course. The lessons, exercises, solutions, capstone,
fast track, and tools are all present and verified on Python 3.10, 3.13, and 3.14. It is a
learning resource, not a production library: there is no package to install, no test suite
beyond the exercise checker, and no versioned releases.

Verified 2026-11-08: new-user deploy test passed from fresh clones on Python 3.10, 3.13, and
3.14. An untouched clone reports 0/10 lessons (Beginner, 0%); completing one exercise moves it
to 1/10 (74/740 points, First Steps unlocked) and the generated certificate reads Python
Apprentice, not Master. The three tools run correctly from the repository root and from any
subdirectory. This pass also refreshed stale Python-version requirements (3.8 through 3.10 are
now end of life) and a few documentation examples.

## License

Apache License 2.0. See [LICENSE](LICENSE).
