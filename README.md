# D-Tools

A collection of useful CLI tools with an interactive wizard interface.

## Features

- **Interactive CLI Wizard** - Easy-to-use menu-driven interface
- **Text Converter** - Convert text between various formats (camelCase, snake_case, kebab-case, etc.)
- **File Organizer** - Organize files by extension or date
- **Extensible** - Easy to add new tools

## Prerequisites

- Python 3.9 or higher
- pip (Python package installer)
- Poetry (optional, but recommended for development)

## Installation

### Option A: Using Poetry (Recommended for Development)

Poetry is a dependency management tool for Python that makes managing packages and virtual environments easier.

**Step 1: Install Poetry (if not already installed)**

```bash
# Windows (PowerShell)
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -

# Linux/macOS/Windows (WSL)
curl -sSL https://install.python-poetry.org | python3 -

# Or using pip
pip install poetry
```

**Step 2: Clone and Setup Project**

```bash
# Clone the repository
git clone <your-repo-url>
cd d-tools

# Install dependencies and create virtual environment
poetry install

# Activate virtual environment (optional, Poetry handles this automatically)
poetry shell
```

**Step 3: Verify Installation**

```bash
# Check if installation was successful
poetry run dtools --version
# Output: D-Tools version 0.1.0
```

### Option B: Using pip (Standard Python Installation)

If you prefer not to use Poetry, you can use pip with a virtual environment.

**Step 1: Clone the Repository**

```bash
git clone <your-repo-url>
cd d-tools
```

**Step 2: Create Virtual Environment**

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows (Command Prompt):
venv\Scripts\activate.bat

# On Windows (PowerShell):
venv\Scripts\Activate.ps1

# On Linux/macOS:
source venv/bin/activate
```

**Step 3: Install Dependencies**

```bash
# Upgrade pip first
pip install --upgrade pip

# Install the package in editable/development mode
pip install -e .
```

**Step 4: Verify Installation**

```bash
# Check if installation was successful
dtools --version
# Output: D-Tools version 0.1.0
```

## Usage

### 🎯 Interactive Wizard (Recommended for Beginners)

The easiest way to use D-Tools is through the interactive wizard. Simply run the command without any arguments:

```bash
# If using Poetry
poetry run dtools

# If using pip (with activated venv)
dtools
```

You'll see a beautiful interactive menu:

```
┌──────────────────────────────────────────────────┐
│                    D-Tools                       │
│   CLI Wizard - Your Collection of Useful Tools   │
│                                                  │
│   Version: 0.1.0                                 │
└──────────────────────────────────────────────────┘

? What would you like to do?
❯ Text Converter - Convert text between different formats
  File Organizer - Organize files by extension or date
  ────────────────────────────────────────────────
  Exit
```

**Navigation:**
- Use **arrow keys** (↑/↓) to navigate
- Press **Enter** to select
- Press **Ctrl+C** to exit anytime

You can also explicitly call the wizard:

```bash
dtools wizard
```

### 🚀 Direct Tool Access

If you already know which tool you want to use, you can run it directly:

```bash
# Text converter
dtools text-converter

# File organizer
dtools file-organizer
```

### 📋 Command Line Options

```bash
# Show version
dtools --version

# Show help and available commands
dtools --help

# Show help for specific tool
dtools text-converter --help
```

## Usage Examples

### Example 1: Text Converter

Convert text between different formats (camelCase, snake_case, kebab-case, PascalCase, etc.)

```bash
# Run text converter
poetry run dtools text-converter

# Follow the interactive prompts:
? Enter the text to convert: hello world
? Select conversion type: camelCase

# Result:
┌─────────────────────────────────┐
│   Converted to camelCase        │
├─────────────────────────────────┤
│ Original: hello world           │
│ Result: helloWorld              │
└─────────────────────────────────┘

? Copy result to clipboard? (requires pyperclip) No
```

**Available conversion types:**
- UPPERCASE
- lowercase
- Title Case
- snake_case
- kebab-case
- camelCase
- PascalCase

### Example 2: File Organizer

Organize files in a directory by extension or modification date.

```bash
# Run file organizer
poetry run dtools file-organizer

# Follow the interactive prompts:
? Enter the directory path to organize: /path/to/messy/folder
? How would you like to organize files? By Extension (group by file type)
? Preview changes without moving files? (dry run) Yes

# Preview table will be shown:
┌───────────────────────────────────────────┐
│   Files to Organize by Extension         │
├─────────────┬────────┬───────────────────┤
│ Extension   │ Count  │ Destination       │
├─────────────┼────────┼───────────────────┤
│ pdf         │ 15     │ pdf               │
│ jpg         │ 23     │ jpg               │
│ png         │ 8      │ png               │
│ txt         │ 5      │ txt               │
└─────────────┴────────┴───────────────────┘

This is a dry run. No files will be moved.
```

**Features:**
- **Dry run mode**: Preview changes before actually moving files
- **Safe operation**: Confirms before making changes
- **Smart grouping**: Groups files by extension into folders
- **Error handling**: Continues on errors and reports them

## Troubleshooting

### Common Issues

**Issue 1: `poetry: command not found`**

Solution: Poetry is not installed or not in PATH. Install using:
```bash
pip install poetry
```

**Issue 2: `ModuleNotFoundError: No module named 'cli'`**

Solution: Make sure you've installed the package:
```bash
# With Poetry
poetry install

# With pip
pip install -e .
```

**Issue 3: `dtools: command not found` (after pip install)**

Solution: Make sure your virtual environment is activated:
```bash
# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

**Issue 4: Import errors when running**

Solution: Reinstall the package in editable mode:
```bash
# With Poetry
poetry install --no-cache

# With pip
pip uninstall dtools
pip install -e .
```

**Issue 5: `pyperclip not installed` warning**

This is an optional feature. To enable clipboard copy functionality:
```bash
# With Poetry
poetry install -E clipboard
# Or
poetry add pyperclip

# With pip
pip install pyperclip
```

The tool will work fine without it, you just won't be able to copy results to clipboard.

### Getting Help

If you encounter any issues:

1. Check the [Issues](https://github.com/your-repo/d-tools/issues) page
2. Make sure all dependencies are installed: `poetry install` or `pip install -e .`
3. Verify Python version: `python --version` (should be 3.9+)
4. Try running with verbose output: `dtools --help`
5. For clipboard issues, ensure `pyperclip` is installed: `pip list | grep pyperclip`

## Available Tools

### 1. Text Converter

Convert text between different formats:
- UPPERCASE
- lowercase
- Title Case
- snake_case
- kebab-case
- camelCase
- PascalCase

**Features:**
- Interactive prompt for input
- Preview before conversion
- Optional clipboard copy (requires `pyperclip`)

### 2. File Organizer

Organize files in a directory:
- By extension (group by file type)
- By date (group by modification date) - Coming soon

**Features:**
- Dry run mode to preview changes
- Safe file moving with error handling
- Clear summary of actions taken

## Development

### Setup Development Environment

```bash
# Install with dev dependencies
poetry install

# Install pre-commit hooks
pre-commit install
```

### Running Tests

```bash
# Run all tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=src --cov-report=html

# Run specific test file
poetry run pytest tests/tools/text_converter/test_converter.py

# View coverage report (opens in browser)
# Report will be in htmlcov/index.html
```

### Code Quality

This project uses several tools to maintain code quality:

```bash
# Format code with black
poetry run black src/ tests/

# Lint with ruff
poetry run ruff check src/ tests/

# Auto-fix ruff issues
poetry run ruff check --fix src/ tests/

# Type check with mypy
poetry run mypy src/

# Run all quality checks at once
poetry run black src/ tests/ && poetry run ruff check src/ tests/ && poetry run mypy src/
```

### Pre-commit Hooks

Pre-commit hooks automatically run quality checks before each commit:

```bash
# Install pre-commit hooks
poetry run pre-commit install

# Run pre-commit on all files manually
poetry run pre-commit run --all-files

# Skip pre-commit hooks (not recommended)
git commit --no-verify
```

### Adding New Tools

To add a new tool:

1. Create a new directory for your tool in `src/tools/` (e.g., `my_tool/`)

2. Create the following files:

**`src/tools/my_tool/__init__.py`:**
```python
"""My Tool - Description of what it does."""

from .core import main_function
from .menu import my_tool_menu

__all__ = ["main_function", "my_tool_menu"]
```

**`src/tools/my_tool/core.py`:**
```python
"""Core functionality for my tool."""

def main_function(param: str) -> str:
    """Main logic for your tool."""
    # Your tool implementation here
    return param
```

**`src/tools/my_tool/menu.py`:**
```python
"""Interactive menu for my tool."""

from rich.console import Console
import questionary

from .core import main_function

console = Console()

def my_tool_menu() -> None:
    """Run my tool interactive menu."""
    console.print("\n[bold cyan]My Tool[/bold cyan]\n")
    # Your interactive menu here
    pass
```

3. Add it to `src/cli/main.py`:

```python
from tools.my_tool import my_tool_menu

# Add to menu choices in get_menu_choice()
choices = [
    "Text Converter - Convert text between different formats",
    "File Organizer - Organize files by extension or date",
    "My Tool - Description of my tool",  # Add here
    questionary.Separator(),
    "Exit"
]

# Add routing in run_wizard()
elif choice.startswith("My Tool"):
    my_tool_menu()

# Add CLI command
@cli.command()
def my_tool() -> None:
    """My tool description."""
    my_tool_menu()
```

4. Create tests in `tests/tools/my_tool/test_core.py`

## Project Structure

```
d-tools/
├── src/
│   ├── cli/
│   │   ├── __init__.py
│   │   └── main.py                    # CLI entry point and wizard
│   └── tools/
│       ├── __init__.py
│       ├── text_converter/            # Text conversion tool
│       │   ├── __init__.py
│       │   ├── converter.py           # Core conversion functions
│       │   └── menu.py                # Interactive menu
│       └── file_organizer/            # File organization tool
│           ├── __init__.py
│           ├── organizer.py           # Core organization functions
│           └── menu.py                # Interactive menu
├── tests/
│   ├── __init__.py
│   └── tools/
│       ├── __init__.py
│       ├── text_converter/
│       │   ├── __init__.py
│       │   └── test_converter.py
│       └── file_organizer/
│           └── __init__.py
├── pyproject.toml                     # Poetry configuration
├── .gitignore
├── .pre-commit-config.yaml
└── README.md
```

## Dependencies

### Core Dependencies (Required)

- **click** - CLI framework for building command-line interfaces
- **questionary** - Interactive prompts and beautiful menus
- **rich** - Beautiful terminal output with colors and formatting

### Optional Dependencies

#### Clipboard Support

For the Text Converter's "copy to clipboard" feature:

**Install with Poetry:**
```bash
# Install with clipboard support
poetry install -E clipboard

# Or install pyperclip separately
poetry add pyperclip
```

**Install with pip:**
```bash
# Install pyperclip
pip install pyperclip

# Or reinstall with extras
pip install -e ".[clipboard]"
```

**Note:** Without `pyperclip`, the Text Converter will still work perfectly, but the clipboard copy feature will be unavailable.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-tool`)
3. Make your changes
4. Run tests and linting
5. Commit your changes (`git commit -m 'Add amazing tool'`)
6. Push to the branch (`git push origin feature/amazing-tool`)
7. Open a Pull Request

## License

MIT License - feel free to use this project for any purpose.

## Roadmap

- [ ] File organizer: organize by date
- [ ] JSON/YAML/TOML converter tool
- [ ] Image resizer tool
- [ ] Hash generator tool
- [ ] CSV/Excel viewer tool
- [ ] Configuration file support
- [ ] Plugin system for third-party tools

## Author

Your Name

## Acknowledgments

- Built with Python and love
- Powered by Click, Questionary, and Rich