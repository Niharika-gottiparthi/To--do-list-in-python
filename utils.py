from datetime import datetime, date
from typing import Optional

def parse_date(s: str) -> str:
    if not s.strip():
        return ""
    fmts = ["%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y"]
    for fmt in fmts:
        try:
            return datetime.strptime(s.strip(), fmt).date().isoformat()
        except ValueError:
            continue
    raise ValueError("Invalid date format. Use YYYY-MM-DD, DD-MM-YYYY, or DD/MM/YYYY.")

def input_nonempty(prompt: str) -> str:
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("Input cannot be empty!")

def input_date(prompt: str) -> str:
    while True:
        s = input(prompt).strip()
        if not s:
            return ""
        try:
            return parse_date(s)
        except ValueError as e:
            print(e)
