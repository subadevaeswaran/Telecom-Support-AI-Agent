import sqlite3
from telecom_hackathon.config.config import Config
from telecom_hackathon.utils.database import get_database
from typing import Optional, Dict

def get_customer_details(customer_id: str) -> Optional[Dict]:
    """
    Fetch customer details from the telecom.db database using direct SQLite query.
    Returns a dictionary with keys: customer_id, name, email, phone_number, service_plan_id, account_status
    """
    db_path = Config.DATABASE_PATH
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT customer_id, name, email, phone_number, service_plan_id, account_status
            FROM customers WHERE customer_id = ?
            """, (customer_id,)
        )
        row = cursor.fetchone()
        conn.close()
        if row and len(row) == 6:
            return {
                "customer_id": row[0],
                "name": row[1],
                "email": row[2],
                "phone_number": row[3],
                "service_plan_id": row[4],
                "account_status": row[5],
            }
    except Exception as e:
        print(f"[ERROR] SQLite fetch failed: {e}")
    return None
