from datetime import datetime, date
import re
import os
import json
import shutil
import tempfile
from typing import Optional


DATE_FORMAT = "%Y-%m-%d" # ISO date

def parse_date(date_str: str) -> date:
    return datetime.strptime(date_str, DATE_FORMAT).date()

def format_date(d: date) -> str:
    return d.strftime(DATE_FORMAT)

def is_valid_amount(value: str) -> bool:
    try:
        v = float(value)
        return v >= 0
    except Exception:
        return False

def ensure_data_dir(path: str = "data") -> str:
    os.makedirs(path, exist_ok=True)
    return path

def safe_write_file(path: str, data: str, mode: str = "w") -> None:
    dirn = os.path.dirname(path) or "."
    fd, tmp = tempfile.mkstemp(dir=dirn)
    try:
        with os.fdopen(fd, mode) as f:
            f.write(data)
        os.replace(tmp, path)
    except Exception:
        if os.path.exists(tmp):
            os.remove(tmp)
            raise