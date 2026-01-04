# seed_db.py
import psycopg2

DB_CONFIG = {
    "dbname": "bank_db",
    "user": "admin",
    "password": "secret_password",
    "host": "localhost",
    "port": "5432"
}

def reset_and_seed():
    try:
        # Connect to Postgres
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        print("--- Resetting Database ---")
        
        # 1. Drop existing tables if they exist
        cur.execute("DROP TABLE IF EXISTS credit_apps CASCADE;")
        cur.execute("DROP TABLE IF EXISTS users CASCADE;")
        
        # 2. Recreate Tables
        cur.execute("""
            CREATE TABLE users (
                id SERIAL PRIMARY KEY,
                username TEXT UNIQUE NOT NULL,
                balance DECIMAL(12,2) DEFAULT 0.00
            );
        """)
        
        cur.execute("""
            CREATE TABLE credit_apps (
                id SERIAL PRIMARY KEY,
                username TEXT REFERENCES users(username),
                amount DECIMAL(12,2),
                status TEXT DEFAULT 'pending'
            );
        """)

        # 3. Seed Initial Data
        sample_users = [('User1', 1250.50), ('User2', 50000.00)]
        for user in sample_users:
            cur.execute("INSERT INTO users (username, balance) VALUES (%s, %s)", user)

        conn.commit()
        print("✅ Database successfully reset and seeded!")

    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()

if __name__ == "__main__":
    reset_and_seed()