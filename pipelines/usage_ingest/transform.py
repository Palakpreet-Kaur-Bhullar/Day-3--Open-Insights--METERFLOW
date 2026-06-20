import logging

import pandas as pd

logger = logging.getLogger(__name__)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    initial = len(df)

    df = df.dropna(subset=["event_id"])
    logger.info("transform: %d rows after dropping null event_id (dropped %d)", len(df), initial - len(df))

    df = (
        df.sort_values("event_time", ascending=True)
          .drop_duplicates(subset=["event_id"], keep="last")
    )
    logger.info("transform: %d rows after dedup on event_id", len(df))

    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df = df.dropna(subset=["quantity"])
    df = df.loc[df["quantity"] >= 0].reset_index(drop=True)
    logger.info("transform: %d rows after quantity coercion and non-negative filter", len(df))

    df["metered"] = df["quantity"] > 0

    return df


def transform(raw: pd.DataFrame) -> pd.DataFrame:
    return clean(raw)
