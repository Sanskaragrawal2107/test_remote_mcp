from fastmcp import FastMCP
import os
import sqlite3

DFLT_DB_PATH = os.path.join(os.path.dirname(__file__), 'expenses.db')

mcp=FastMCP("Expenses Tracker")

def init_db():
    with sqlite3.connect(DFLT_DB_PATH) as c:
        c.execute('''CREATE TABLE IF NOT EXISTS expenses
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      amount REAL NOT NULL,
                      category TEXT NOT NULL,
                      subcategory TEXT DEFAULT '',
                      date TEXT NOT NULL,
                      note TEXT DEFAULT ''
                      )
                      ''')

init_db()

@mcp.tool
def add_expense(amount: float, category: str, subcategory: str = '', date: str = '', note: str = '') -> str:
    """Add a new expense entry have category, subcategory, date (YYYY-MM-DD), amount, and  note"""
    with sqlite3.connect(DFLT_DB_PATH) as c:
        cur = c.execute('''INSERT INTO expenses (amount, category, subcategory, date, note)
                          VALUES (?, ?, ?, ?, ?)''',
                         (amount, category, subcategory, date, note))
        return {"status": 'ok', 'id': cur.lastrowid}

@mcp.tool
def list_expenses(start_date, end_date):
    """list all expenses between start_date and end_date (inclusive)"""
    with sqlite3.connect(DFLT_DB_PATH) as c:
        cursor = c.execute('SELECT id, amount, category, subcategory, date, note FROM expenses where date between ? and ? order by id asc', (start_date, end_date))
        cols = [d[0] for d in cursor.description]
        return [dict(zip(cols, row)) for row in cursor.fetchall()]

if __name__ == "__main__":
    mcp.run()