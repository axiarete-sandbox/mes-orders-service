from fastapi import FastAPI
from .db import pool

app = FastAPI(title='mes-orders-service')

@app.get('/lots/{lot_id}')
def get_lot(lot_id: str):
    with pool().connection() as c:
        return c.execute('select * from lots where id = %s', (lot_id,)).fetchone()

@app.get('/lots/{lot_id}/status')
def lot_status(lot_id: str):
    with pool().connection() as c:
        return c.execute('select status from lots where id = %s', (lot_id,)).fetchone()
