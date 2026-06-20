import datetime
from pathlib import Path

from sqlalchemy import Engine

from .extract import extract
from .transform import transform
from .load import load


def run(csv_path: str | Path, date: datetime.date, engine: Engine) -> int:
    raw = extract(csv_path, date)
    records = transform(raw)
    return load(records, engine)
