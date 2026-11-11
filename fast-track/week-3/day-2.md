# Week 3, Day 2: String Formatting - Clean Output

**Goal**: Master f-strings and string formatting for professional output.

---

## The Concept (5 min)

Python has multiple string formatting methods. f-strings (Python 3.6+) are the modern standard.

```python
name = "Alice"
age = 30

# f-string (recommended)
message = f"Hello, {name}. You are {age} years old."

# .format() method (older)
message = "Hello, {}. You are {} years old.".format(name, age)

# % formatting (legacy)
message = "Hello, %s. You are %d years old." % (name, age)
```

**f-strings can contain expressions**:
```python
x = 10
print(f"Double: {x * 2}")           # "Double: 20"
print(f"Type: {type(x).__name__}")  # "Type: int"
print(f"Upper: {name.upper()}")     # "Upper: ALICE"
```

---

## Format Specifications

The format spec goes after a colon: `{value:spec}`

**Number formatting**:
```python
n = 42
pi = 3.14159265

f"{n:d}"        # "42" - integer
f"{n:5d}"       # "   42" - width 5, right-aligned
f"{n:05d}"      # "00042" - zero-padded
f"{n:+d}"       # "+42" - show sign

f"{pi:f}"       # "3.141593" - float (default 6 decimals)
f"{pi:.2f}"     # "3.14" - 2 decimal places
f"{pi:10.2f}"   # "      3.14" - width 10, 2 decimals
f"{pi:010.2f}"  # "0000003.14" - zero-padded

f"{1234567:,}"  # "1,234,567" - thousands separator
f"{0.85:.1%}"   # "85.0%" - percentage
f"{255:x}"      # "ff" - hexadecimal
f"{255:b}"      # "11111111" - binary
```

**String formatting**:
```python
s = "hello"

f"{s:10}"       # "hello     " - width 10, left-aligned (default)
f"{s:>10}"      # "     hello" - right-aligned
f"{s:^10}"      # "  hello   " - centered
f"{s:*^10}"     # "**hello***" - centered with fill char
f"{s:.3}"       # "hel" - truncate to 3 chars
f"{s:>10.3}"    # "       hel" - truncate and align
```

**Alignment summary**:
| Spec | Meaning |
|------|---------|
| `<` | Left align |
| `>` | Right align |
| `^` | Center |
| `=` | Pad after sign (numbers) |

---

## Exercise 1: Formatting Practice

Create `week-3/project/formatting.py`:

```python
"""
String Formatting Practice
"""

print("=== Number Formatting ===\n")

# Integers
count = 42
big_num = 1234567890

print(f"Count: {count}")
print(f"Padded: {count:05d}")
print(f"With sign: {count:+d}")
print(f"Big number: {big_num:,}")
print(f"Big number (underscore): {big_num:_}")

# Floats
price = 19.99
ratio = 0.8567
tiny = 0.00000123

print(f"\nPrice: ${price:.2f}")
print(f"Ratio: {ratio:.1%}")
print(f"Scientific: {tiny:.2e}")

# Alignment
print(f"\n{'Left':<10}|{'Center':^10}|{'Right':>10}")
print(f"{42:<10}|{42:^10}|{42:>10}")

print("\n=== Table Formatting ===\n")

# Data
products = [
    {"name": "Widget", "price": 9.99, "qty": 100},
    {"name": "Gadget", "price": 24.99, "qty": 50},
    {"name": "Gizmo", "price": 149.99, "qty": 10},
    {"name": "Thingamajig", "price": 4.99, "qty": 500},
]

# Header
print(f"{'Product':<15} {'Price':>10} {'Qty':>8} {'Total':>12}")
print("-" * 47)

# Rows
total = 0
for p in products:
    line_total = p["price"] * p["qty"]
    total += line_total
    print(f"{p['name']:<15} ${p['price']:>9.2f} {p['qty']:>8} ${line_total:>11,.2f}")

print("-" * 47)
print(f"{'Grand Total':<15} {'':<10} {'':<8} ${total:>11,.2f}")

print("\n=== Progress Bar ===\n")

def progress_bar(current, total, width=40):
    """Create a text progress bar."""
    percent = current / total
    filled = int(width * percent)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {percent:>6.1%}"

for i in range(0, 101, 20):
    print(progress_bar(i, 100))

print("\n=== Status Display ===\n")

statuses = [
    ("Database", "Connected", True),
    ("Cache", "Warming up", False),
    ("API", "Ready", True),
    ("Queue", "Processing", False),
]

for name, status, ok in statuses:
    indicator = "✓" if ok else "○"
    color_status = status if ok else f"[{status}]"
    print(f"  {indicator} {name:<12} {color_status}")
```

---

## Exercise 2: Report Generator

Create `week-3/project/report_generator.py`:

```python
"""
Report Generator
Create formatted text reports
"""
from datetime import datetime

class ReportGenerator:
    """Generate formatted text reports."""
    
    def __init__(self, title, width=60):
        self.title = title
        self.width = width
        self.sections = []
    
    def add_header(self):
        """Add report header."""
        now = datetime.now()
        lines = [
            "=" * self.width,
            f"{self.title:^{self.width}}",
            f"{'Generated: ' + now.strftime('%Y-%m-%d %H:%M'):^{self.width}}",
            "=" * self.width,
            ""
        ]
        self.sections.append("\n".join(lines))
    
    def add_section(self, title):
        """Add a section header."""
        lines = [
            "",
            f"--- {title} " + "-" * (self.width - len(title) - 5),
            ""
        ]
        self.sections.append("\n".join(lines))
    
    def add_key_value(self, key, value, key_width=20):
        """Add a key-value line."""
        self.sections.append(f"{key:<{key_width}}: {value}")
    
    def add_table(self, headers, rows, col_widths=None):
        """Add a formatted table."""
        if col_widths is None:
            # Auto-calculate widths
            col_widths = [
                max(len(str(h)), max(len(str(row[i])) for row in rows))
                for i, h in enumerate(headers)
            ]
        
        # Header
        header_line = " | ".join(
            f"{h:<{col_widths[i]}}" for i, h in enumerate(headers)
        )
        separator = "-+-".join("-" * w for w in col_widths)
        
        lines = [header_line, separator]
        
        # Rows
        for row in rows:
            row_line = " | ".join(
                f"{str(row[i]):<{col_widths[i]}}" for i in range(len(headers))
            )
            lines.append(row_line)
        
        self.sections.append("\n".join(lines))
    
    def add_bar_chart(self, data, max_width=40):
        """Add a horizontal bar chart."""
        if not data:
            return
        
        max_value = max(v for _, v in data)
        max_label = max(len(str(label)) for label, _ in data)
        
        lines = []
        for label, value in data:
            bar_width = int((value / max_value) * max_width) if max_value > 0 else 0
            bar = "█" * bar_width
            lines.append(f"{label:>{max_label}} | {bar} {value}")
        
        self.sections.append("\n".join(lines))
    
    def add_text(self, text):
        """Add plain text."""
        self.sections.append(text)
    
    def add_blank_line(self):
        """Add a blank line."""
        self.sections.append("")
    
    def generate(self):
        """Generate the complete report."""
        return "\n".join(self.sections)
    
    def save(self, filepath):
        """Save report to file."""
        with open(filepath, "w") as f:
            f.write(self.generate())


# Test the report generator
if __name__ == "__main__":
    report = ReportGenerator("Monthly Sales Report", width=60)
    
    report.add_header()
    
    report.add_section("Summary")
    report.add_key_value("Total Revenue", "$45,230.00")
    report.add_key_value("Orders", "1,234")
    report.add_key_value("Average Order", "$36.67")
    report.add_key_value("Growth", "+12.5%")
    
    report.add_section("Top Products")
    report.add_table(
        headers=["Product", "Units", "Revenue"],
        rows=[
            ["Widget Pro", 450, "$8,955.00"],
            ["Gadget Plus", 320, "$7,680.00"],
            ["Super Gizmo", 180, "$5,400.00"],
            ["Basic Widget", 890, "$4,450.00"],
        ]
    )
    
    report.add_section("Sales by Region")
    report.add_bar_chart([
        ("North", 12500),
        ("South", 8900),
        ("East", 15200),
        ("West", 8630),
    ])
    
    report.add_section("Notes")
    report.add_text("- Q4 promotions drove 15% increase in widget sales")
    report.add_text("- New product launch scheduled for next month")
    report.add_text("- Customer satisfaction score: 4.7/5.0")
    
    print(report.generate())
```

---

## Exercise 3: Log Formatter

Create `week-3/project/log_formatter.py`:

```python
"""
Log Formatter
Format log entries consistently
"""
from datetime import datetime
from enum import Enum

class LogLevel(Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARN"
    ERROR = "ERROR"
    CRITICAL = "CRIT"

class LogFormatter:
    """Format log messages with consistent structure."""
    
    # Format templates
    FORMATS = {
        "simple": "{timestamp} [{level}] {message}",
        "detailed": "{timestamp} | {level:<5} | {source:<20} | {message}",
        "json": '{{"timestamp": "{timestamp}", "level": "{level}", "source": "{source}", "message": "{message}"}}',
        "compact": "[{level_short}] {message}",
    }
    
    def __init__(self, format_name="simple", timestamp_format="%Y-%m-%d %H:%M:%S"):
        self.format_template = self.FORMATS.get(format_name, self.FORMATS["simple"])
        self.timestamp_format = timestamp_format
    
    def format(self, level, message, source="main", **extra):
        """Format a log entry."""
        timestamp = datetime.now().strftime(self.timestamp_format)
        
        # Handle LogLevel enum
        if isinstance(level, LogLevel):
            level_str = level.value
            level_short = level_str[0]
        else:
            level_str = str(level).upper()
            level_short = level_str[0]
        
        return self.format_template.format(
            timestamp=timestamp,
            level=level_str,
            level_short=level_short,
            source=source,
            message=message,
            **extra
        )
    
    def debug(self, message, **kwargs):
        return self.format(LogLevel.DEBUG, message, **kwargs)
    
    def info(self, message, **kwargs):
        return self.format(LogLevel.INFO, message, **kwargs)
    
    def warning(self, message, **kwargs):
        return self.format(LogLevel.WARNING, message, **kwargs)
    
    def error(self, message, **kwargs):
        return self.format(LogLevel.ERROR, message, **kwargs)
    
    def critical(self, message, **kwargs):
        return self.format(LogLevel.CRITICAL, message, **kwargs)


class TableFormatter:
    """Format data as ASCII tables."""
    
    @staticmethod
    def format(data, headers=None, align="left"):
        """
        Format list of dicts or list of lists as table.
        
        Args:
            data: List of dicts or list of lists
            headers: Column headers (auto-detected for dicts)
            align: "left", "right", or "center"
        """
        if not data:
            return ""
        
        # Handle list of dicts
        if isinstance(data[0], dict):
            if headers is None:
                headers = list(data[0].keys())
            rows = [[str(row.get(h, "")) for h in headers] for row in data]
        else:
            rows = [[str(cell) for cell in row] for row in data]
            if headers is None:
                headers = [f"Col{i}" for i in range(len(rows[0]))]
        
        # Calculate column widths
        widths = [
            max(len(h), max(len(row[i]) for row in rows))
            for i, h in enumerate(headers)
        ]
        
        # Alignment
        align_spec = {"left": "<", "right": ">", "center": "^"}[align]
        
        # Build table
        lines = []
        
        # Header
        header_line = " | ".join(f"{h:{align_spec}{widths[i]}}" for i, h in enumerate(headers))
        lines.append(header_line)
        lines.append("-+-".join("-" * w for w in widths))
        
        # Rows
        for row in rows:
            row_line = " | ".join(f"{row[i]:{align_spec}{widths[i]}}" for i in range(len(headers)))
            lines.append(row_line)
        
        return "\n".join(lines)


# Test formatters
if __name__ == "__main__":
    print("=== Log Formatter Test ===\n")
    
    # Simple format
    simple = LogFormatter("simple")
    print(simple.info("Application started"))
    print(simple.warning("Low memory"))
    print(simple.error("Connection failed"))
    
    print("\n--- Detailed Format ---\n")
    detailed = LogFormatter("detailed")
    print(detailed.info("User logged in", source="auth.service"))
    print(detailed.warning("Rate limit approaching", source="api.gateway"))
    print(detailed.error("Database timeout", source="db.connection"))
    
    print("\n--- JSON Format ---\n")
    json_fmt = LogFormatter("json")
    print(json_fmt.info("Request processed", source="api"))
    
    print("\n=== Table Formatter Test ===\n")
    
    data = [
        {"name": "Alice", "role": "Admin", "status": "Active"},
        {"name": "Bob", "role": "User", "status": "Inactive"},
        {"name": "Charlie", "role": "User", "status": "Active"},
    ]
    
    print(TableFormatter.format(data))
    
    print("\n--- Right Aligned ---\n")
    numbers = [
        ["Item", "Qty", "Price"],
        ["Widget", "100", "$9.99"],
        ["Gadget", "50", "$24.99"],
        ["Gizmo", "10", "$149.99"],
    ]
    print(TableFormatter.format(numbers[1:], headers=numbers[0], align="right"))
```

---

## Multiline f-strings

```python
# For complex formatting, use multiline
user = {"name": "Alice", "email": "alice@example.com", "role": "admin"}

message = f"""
User Profile
============
Name:  {user['name']}
Email: {user['email']}
Role:  {user['role'].title()}
"""

# Or build incrementally
lines = [
    f"Name:  {user['name']}",
    f"Email: {user['email']}",
    f"Role:  {user['role'].title()}",
]
message = "\n".join(lines)
```

---

## Key Takeaways

1. f-strings: `f"text {variable}"` - the modern way
2. Format specs: `{value:width.precision type}`
3. Alignment: `<` left, `>` right, `^` center
4. Numbers: `,` for thousands, `.2f` for decimals, `%` for percent
5. Build formatters as reusable classes
6. Keep format strings readable; complex logic goes in variables

---

## Tomorrow's Preview

Day 3: Modules and imports. We'll organize our utility code into a proper package structure.

---

*Format the output from your Week 1-2 projects. Make them look professional.*
