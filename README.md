# Word Scramble Website

A Flask website built around the original Word Scramble Python project.

## Features
- Five categories: Birds, Mammals, Fruits, Countries, and Sports
- Three levels: Easy, Medium, and Hard
- Three lives per level
- Random word selection and letter scrambling
- Case-insensitive answer checking
- 10 points for each completed level (maximum 30)
- Responsive dark game-themed interface

## Run in VS Code

1. Open this folder in VS Code.
2. Open **Terminal → New Terminal**.
3. (Recommended) Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate it on Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, you can skip activation and use `python -m pip` below.

5. Install Flask:

   ```bash
   python -m pip install -r requirements.txt
   ```

6. Start the website:

   ```bash
   python app.py
   ```

7. Open the local address printed in the terminal, usually `http://127.0.0.1:5000`.

## Project structure

```text
Word_Scramble_Website/
├── app.py
├── game_data.py
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── game.html
│   ├── result.html
│   └── 404.html
└── static/
    ├── style.css
    └── images/
```

## Notes on the refactor

The original program used terminal `input()` and `print()` calls. In a website, HTML forms collect user input and Flask routes process it. The word categories and difficulty progression have been retained. Spelling/list issues were corrected; lives reset at each level; input validation, score tracking, and replay were added. The Mammals hard list uses `WOMBAT` in place of `AXOLOTL`, because an axolotl is an amphibian rather than a mammal.

This is a local development version. Before deploying it publicly, set a strong random `SECRET_KEY`, turn off Flask debug mode, and use a production WSGI server.
