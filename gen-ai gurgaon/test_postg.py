import psycopg2

try:
    conn = psycopg2.connect(
        dbname="users_db",
        user="postgres",
        password="postgres",
        host="localhost",
        port=5432
    )
    print("✅ Connected to DB successfully!")
    conn.close()
except Exception as e:
    print("❌ Error:", e)

