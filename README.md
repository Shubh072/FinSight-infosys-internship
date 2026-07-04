# Modern Python GUI Application with CustomTkinter

This project contains a fully configured boilerplate setup for a modern desktop application built using Python and **CustomTkinter** (a wrapper on top of standard `tkinter` providing dark mode, modern styling, and scalable UI elements).

## Getting Started

### Option 1: Using the Virtual Environment (Recommended)

Since `python` is not mapped directly on your system, we have created a Python virtual environment (`.venv`) for you. 

To run the application using this environment:
- **On PowerShell**:
  ```powershell
  .\.venv\Scripts\python main.py
  ```
- **On Command Prompt (cmd)**:
  ```cmd
  .venv\Scripts\python main.py
  ```

### Option 2: Using the Python Launcher

If you prefer to run it globally (without activating the virtual environment):
```powershell
py main.py
```

## Project Structure

- [main.py](file:///c:/Users/shubh/OneDrive/Desktop/infosys_project/main.py): The main entry point containing the GUI implementation:
  - Sidebar navigation menu
  - Dynamic appearance mode switching (System / Light / Dark)
  - Layout scaling option menu
  - Main text logging view and input field
  - Multi-tab options and parameter configuration controls
