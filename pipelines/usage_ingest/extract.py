import datetime
import logging
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)


def extract(csv_path: str | Path, date: datetime.date) -> pd.DataFrame:
    path = Path(csv_path)
    logger.info("extract: reading %s", path)

    df = pd.read_csv(path, parse_dates=["event_date"])
    logger.info("extract: %d total rows in file", len(df))

    mask = df["event_date"].dt.date == date
    result = df.loc[mask].reset_index(drop=True)
    logger.info("extract: %d rows for date %s", len(result), date)

    return result
