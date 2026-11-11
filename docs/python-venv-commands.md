# Python Virtual Environment Commands Reference

**Requirement:** Python 3.11+ with the built-in `venv` module ✅ (3.8-3.10 are end of life)  
**Using:** Built-in `venv` module - no additional installation needed

## Virtual Environment Management

### List All Virtual Environments
```bash
find . -name "pyvenv.cfg" -exec dirname {} \;
```

### Create Virtual Environment
```bash
python3 -m venv myenv
```

### Activate Virtual Environment
```bash
source myenv/bin/activate
```

### Deactivate Virtual Environment
```bash
deactivate
```

### Remove Virtual Environment
```bash
rm -rf myenv
```

## Package Management

### Install Packages
```bash
pip install package_name
pip install package_name==1.2.3
pip install -r requirements.txt
pip install -e .
```

### List Installed Packages
```bash
pip list
pip list --outdated
pip show package_name
```

### Export/Import Environment
```bash
pip freeze > requirements.txt
pip install -r requirements.txt
```

### Update Packages
```bash
pip install --upgrade package_name
pip install --upgrade pip
```

## Python Version Management

### Check Python Version
```bash
python3 --version
which python3
```

## Useful Python Commands

### Run Python
```bash
python3
python3 script.py
python3 -m module_name
```

### Python Development Tools
```bash
pip install black
black script.py
pip install flake8
flake8 script.py
pip install mypy
mypy script.py
pip install pytest
pytest
```

### Jupyter Notebook
```bash
pip install jupyter
jupyter notebook
jupyter lab
jupyter notebook list
```

### Python Package Development
```bash
touch setup.py
touch __init__.py
pip install -e .
python3 setup.py sdist bdist_wheel
```

## Environment Variables
```bash
export PYTHONPATH="/path/to/your/project"
export PIP_DISABLE_PIP_VERSION_CHECK=1
```

## Troubleshooting

### Common Issues
```bash
pip install --user package_name
pip cache purge
pip uninstall package_name
python3 -c "import sys; print(sys.path)"
python3 -m site
```

### Virtual Environment Issues
```bash
deactivate
rm -rf myenv
python3 -m venv myenv
source myenv/bin/activate
pip install -r requirements.txt
```

## Best Practices

1. **Always use virtual environments** for Python projects
2. **Pin package versions** in requirements.txt
3. **Keep requirements.txt updated** when adding new packages
4. **Use .gitignore** to exclude virtual environment directories
5. **Activate virtual environment** before installing packages

## Quick Reference Card
```bash
python3 -m venv myenv                         # Create environment
source myenv/bin/activate                     # Activate
pip install -r requirements.txt              # Install dependencies
pip freeze > requirements.txt                # Export dependencies
deactivate                                    # Deactivate environment
find . -name "pyvenv.cfg" -exec dirname {} \; # List venv directories
```
