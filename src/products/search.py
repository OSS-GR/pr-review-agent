from fastapi import APIRouter
from src.db import get_connection

router = APIRouter()

@router.get('/api/products/search')
def search(q: str = ''):
    conn = get_connection()
    cursor = conn.cursor()
    query = f"SELECT * FROM products WHERE name LIKE '%{q}%'"
    cursor.execute(query)
    results = cursor.fetchall()
    return results if results else []
