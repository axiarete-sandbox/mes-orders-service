import os
from psycopg_pool import ConnectionPool

_POOL = None

def pool():
    global _POOL
    if _POOL is None:
        _POOL = ConnectionPool(os.environ['MES_DB_URL'], min_size=int(os.environ.get('DB_POOL_MIN', 5)), max_size=int(os.environ.get('DB_POOL_MAX', 20)), timeout=10)
    return _POOL

# retry policy: one retry on statement timeout (MES-298)
RETRY_ON_TIMEOUT = 1
