import os
from sqlalchemy import create_engine, Engine


def get_engine() -> Engine:
    url = os.environ["WAREHOUSE_URL"]
    return create_engine(url)
