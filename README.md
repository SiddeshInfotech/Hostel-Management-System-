# Hostel Management System - Backend

This is the backend repository for the Hostel Management System, built using Python and the Flask framework.

## Project Structure

```text
Hostel_Management/
│
├── config.py              # Configuration classes (Dev, Test, Prod)
├── run.py                 # Application entry point (runs the app)
├── requirements.txt       # Project dependencies
├── .gitignore             # Files and directories to ignore in Git
├── README.md              # Project documentation and setup instructions
│
└── app/                   # Main application package
    ├── __init__.py        # App factory function (creates Flask app instance)
    ├── models/            # Database models directory (empty placeholder)
    ├── routes/            # Blueprint routes / Controller layer (empty placeholder)
    ├── services/          # Business logic layer (empty placeholder)
    └── utils/             # Utility and helper functions directory (empty placeholder)
```

## Setup & Running Guide

### 1. Prerequisites
- Python 3.10 or higher installed.

### 2. Create and Activate Virtual Environment
- **Windows (PowerShell)**:
  ```powershell
  python -m venv .venv
  .venv\Scripts\Activate.ps1
  ```
- **Linux/macOS**:
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Running the Project
To run the server locally:
```bash
python run.py
```
By default, the server will start on `http://127.0.0.1:5000/`.
