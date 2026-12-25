# SmartCalc 🧮

A modern desktop calculator built using Python and Tkinter.

## Features

- Basic arithmetic operations
- Modulus calculations
- Decimal and negative number support
- Memory functions (MC, MR, MS, M+, M−)
- Calculation history tape
- Persistent history using JSON
- Keyboard support
- Error handling
- Modular Python architecture

## Technology Stack

- Python
- Tkinter
- JSON
- PyInstaller

## Project Structure

```text
SmartCalc/
├── main.py
├── modules/
│   ├── calculator.py
│   ├── memory.py
│   ├── history.py
│   └── ui.py
├── assets/
├── data/
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Kunal34321/SmartCalc/
```

Run the application:

```bash
python main.py
```

## Build Windows Executable

```bash
python -m pip install pyinstaller
python -m PyInstaller --onefile --windowed --name SmartCalc main.py
```

The executable will be generated inside the `dist` directory.

## Developer

Created as a Python desktop application development project.
