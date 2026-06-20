import logging

import pandas as pd
from sqlalchemy import Engine

logger = logging.getLogger(__name__)

_TABLE = "fact_usage"


def load(df: pd.DataFrame, engine: Engine) -> int:
    row_count = len(df)
    logger.info("load: writing %d rows to %s", row_count, _TABLE)

    df.to_sql(_TABLE, engine, if_exists="append", index=False)
    logger.info("load: done")

    return row_count
