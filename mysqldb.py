import mysql.connector
from config import Config
from state import AgentState



def order_db_node(_: AgentState) -> AgentState:
    print("DEBUG: Connecting to MySQL...")
    conn = mysql.connector.connect(
        host=Config.DB_HOST,
        port=Config.DB_PORT,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME
    )
    print("DEBUG: Connected")

    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM orders")
    rows = cur.fetchall()

    cur.close()
    conn.close()
    context=[
        f"Order ID: {row['order_id']},"
        f"User name: {row['user_name']}," 
         f"Item: {row['items']}," 
          f"Status: {row['status']}"
          for row in rows
    ]

    return {
        "context": context
    }


    # 🔴 THIS PART IS MANDATORY
    if __name__ == "__main__":
        print("DEBUG: mysqldb.py started")

        try:
            orders = order_db_node({})
            if not orders:
                print("DEBUG: No data found in table")
            else:
                for o in orders:
                    print(o)
        except Exception as e:
            print("ERROR:", e)
