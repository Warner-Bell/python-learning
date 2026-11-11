# Week 3, Day 4: Virtual Environments - Isolated Dependencies

**Goal**: Manage project dependencies with virtual environments.

---

## The Concept (5 min)

Virtual environments isolate Python packages per project. Without them:
- Project A needs `requests==2.25`
- Project B needs `requests==2.28`
- Conflict.

With virtual environments, each project has its own package versions.

---

## Creating Virtual Environments

**Built-in venv (recommended)**:
```bash
# Create
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Deactivate
deactivate
```

**Your prompt changes when activated**:
```
(venv) C:\projects\myapp>
```

---

## Managing Packages

**pip basics**:
```bash
# Install package
pip install requests

# Install specific version
pip install requests==2.28.0

# Install from requirements file
pip install -r requirements.txt

# Upgrade package
pip install --upgrade requests

# Uninstall
pip uninstall requests

# List installed packages
pip list

# Show package info
pip show requests

# Freeze current packages to file
pip freeze > requirements.txt
```

---

## Exercise 1: Set Up a Project Environment

```bash
# 1. Create project directory
mkdir week-3/project/myproject
cd week-3/project/myproject

# 2. Create virtual environment
python -m venv venv

# 3. Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
# source venv/bin/activate

# 4. Install packages
pip install requests python-dotenv

# 5. Freeze requirements
pip freeze > requirements.txt

# 6. Check requirements.txt
type requirements.txt  # Windows
# cat requirements.txt  # Mac/Linux
```

Your `requirements.txt` should look like:
```
certifi==2023.7.22
charset-normalizer==3.3.2
idna==3.6
python-dotenv==1.0.0
requests==2.31.0
urllib3==2.1.0
```

---

## Exercise 2: Requirements Files

Create `week-3/project/myproject/requirements.txt`:

```
# Core dependencies
requests>=2.28.0,<3.0.0
python-dotenv>=1.0.0

# Development dependencies (optional)
# pytest>=7.0.0
# black>=23.0.0
```

**Version specifiers**:
| Specifier | Meaning |
|-----------|---------|
| `==2.28.0` | Exact version |
| `>=2.28.0` | Minimum version |
| `<=2.28.0` | Maximum version |
| `>=2.28.0,<3.0.0` | Range |
| `~=2.28.0` | Compatible release (~= 2.28.x) |

**Split requirements files**:
```
requirements/
├── base.txt      # Core dependencies
├── dev.txt       # Development tools
└── prod.txt      # Production-only
```

`requirements/dev.txt`:
```
-r base.txt
pytest>=7.0.0
black>=23.0.0
mypy>=1.0.0
```

Install with: `pip install -r requirements/dev.txt`

---

## Exercise 3: Environment Configuration

Create `week-3/project/myproject/config.py`:

```python
"""
Environment-based configuration using python-dotenv.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

class Config:
    """Application configuration from environment variables."""
    
    # Required settings (will raise if missing)
    @property
    def api_key(self):
        key = os.getenv("API_KEY")
        if not key:
            raise ValueError("API_KEY environment variable required")
        return key
    
    # Optional settings with defaults
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # Database
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "5432"))
    DB_NAME = os.getenv("DB_NAME", "myapp")
    
    # API settings
    API_BASE_URL = os.getenv("API_BASE_URL", "https://api.example.com")
    API_TIMEOUT = int(os.getenv("API_TIMEOUT", "30"))
    
    @classmethod
    def from_env(cls, env_file=None):
        """Load config from specific env file."""
        if env_file:
            load_dotenv(env_file, override=True)
        return cls()
    
    def __repr__(self):
        return (
            f"Config(DEBUG={self.DEBUG}, LOG_LEVEL={self.LOG_LEVEL}, "
            f"DB_HOST={self.DB_HOST})"
        )


# Create default config instance
config = Config()
```

Create `week-3/project/myproject/.env.example`:

```bash
# Copy this to .env and fill in values

# API Configuration
API_KEY=your_api_key_here
API_BASE_URL=https://api.example.com
API_TIMEOUT=30

# Database
DB_HOST=localhost
DB_PORT=5432
DB_NAME=myapp

# Application
DEBUG=false
LOG_LEVEL=INFO
```

Create `week-3/project/myproject/.env`:

```bash
# Local development settings
API_KEY=dev_key_12345
DEBUG=true
LOG_LEVEL=DEBUG
```

**Important**: Add `.env` to `.gitignore`:
```
# .gitignore
.env
*.pyc
__pycache__/
venv/
```

---

## Exercise 4: Project Structure

Create a complete project structure:

```
myproject/
├── venv/                 # Virtual environment (don't commit)
├── src/
│   └── myproject/
│       ├── __init__.py
│       ├── config.py
│       ├── main.py
│       └── utils/
│           ├── __init__.py
│           └── helpers.py
├── tests/
│   ├── __init__.py
│   └── test_main.py
├── .env                  # Local config (don't commit)
├── .env.example          # Template (commit this)
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

**`src/myproject/__init__.py`**:
```python
"""MyProject - A sample Python project."""

__version__ = "0.1.0"
```

**`src/myproject/main.py`**:
```python
"""Main application entry point."""

from .config import config

def main():
    """Run the application."""
    print(f"Starting MyProject v{__version__}")
    print(f"Debug mode: {config.DEBUG}")
    print(f"Log level: {config.LOG_LEVEL}")
    
    if config.DEBUG:
        print(f"Config: {config}")

if __name__ == "__main__":
    from . import __version__
    main()
```

**`.gitignore`**:
```
# Virtual environment
venv/
.venv/
env/

# Environment files
.env
.env.local

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
dist/
*.egg-info/

# IDE
.idea/
.vscode/
*.swp
*.swo

# Testing
.pytest_cache/
.coverage
htmlcov/

# OS
.DS_Store
Thumbs.db
```

**`README.md`**:
```markdown
# MyProject

A sample Python project with proper structure.

## Setup

1. Create virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate it:
   ```bash
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   # For development:
   pip install -r requirements-dev.txt
   ```

4. Copy environment template:
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

## Usage

```bash
python -m myproject.main
```

## Development

Run tests:
```bash
pytest
```

Format code:
```bash
black src/
```
```

---

## Common Commands Reference

```bash
# Create environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Deactivate
deactivate

# Install from requirements
pip install -r requirements.txt

# Save current packages
pip freeze > requirements.txt

# Upgrade pip itself
python -m pip install --upgrade pip

# Install package in editable mode (for development)
pip install -e .

# Check for outdated packages
pip list --outdated

# Install specific Python version packages
python3.11 -m pip install requests
```

---

## Key Takeaways

1. Always use virtual environments for projects
2. `python -m venv venv` creates, `activate` enables
3. `requirements.txt` tracks dependencies
4. `.env` files store secrets (never commit them)
5. `.gitignore` keeps venv and secrets out of git
6. Use version specifiers to control package versions

---

## Tomorrow's Preview

Day 5: pip and publishing. We'll make our utility package installable.

---

*Set up a virtual environment for your Week 1-2 projects. Add requirements.txt files.*
