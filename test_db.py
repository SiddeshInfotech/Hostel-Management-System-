import os
import pymysql
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def test_mysql_connection():
    # Fetch database configuration from environment variables
    db_host = os.getenv("DB_HOST", "localhost")
    db_port = int(os.getenv("DB_PORT", 3306))
    db_user = os.getenv("DB_USERNAME", "root")
    db_password = os.getenv("DB_PASSWORD", "")
    db_name = os.getenv("DB_NAME", "hostel_management")

    print("--- Testing MySQL Connection ---")
    print(f"Connecting to MySQL server at {db_host}:{db_port} as user '{db_user}'...")

    # Step 1: Connect to MySQL server (without selecting the database first, to check server status)
    try:
        connection = pymysql.connect(
            host=db_host,
            port=db_port,
            user=db_user,
            password=db_password
        )
        print("Connected to MySQL server successfully.")
    except pymysql.err.OperationalError as e:
        error_code, error_msg = e.args
        print("\n[ERROR] Connection to MySQL server failed!")
        print(f"Details: {error_msg} (Error Code: {error_code})")
        print("\n--- POSSIBLE SOLUTIONS ---")
        if error_code == 2003:
            print("1. The MySQL service is not running on your machine.")
            print("   - On Windows: Open 'Services' app, find 'MySQL' (or 'MariaDB'), and click 'Start'.")
            print("   - Alternatively, start MySQL from XAMPP Control Panel, WampServer, or Laragon if you use them.")
            print("2. The port or host configuration is incorrect.")
            print(f"   - Please check your '.env' file: DB_HOST={db_host}, DB_PORT={db_port}.")
        elif error_code == 1045:
            print("1. Access denied! The username or password in '.env' is incorrect.")
            print(f"   - Check '.env' and verify DB_USERNAME={db_user} and DB_PASSWORD.")
        else:
            print("Please ensure your MySQL server is installed, running, and accessible with the credentials in '.env'.")
        return False
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")
        return False

    # Step 2: Ensure the target database exists
    try:
        with connection.cursor() as cursor:
            # Check if database exists
            cursor.execute(f"SHOW DATABASES LIKE '{db_name}';")
            result = cursor.fetchone()
            if not result:
                print(f"Database '{db_name}' does not exist. Creating it now...")
                cursor.execute(f"CREATE DATABASE {db_name};")
                connection.commit()
                print(f"Database '{db_name}' created successfully.")
            else:
                print(f"Database '{db_name}' already exists.")
    except Exception as e:
        print(f"\n[ERROR] Failed to check/create database '{db_name}': {e}")
        connection.close()
        return False

    # Close initial connection
    connection.close()

    # Step 3: Test connection to the specific database
    try:
        db_connection = pymysql.connect(
            host=db_host,
            port=db_port,
            user=db_user,
            password=db_password,
            database=db_name
        )
        print("\nDatabase Connected Successfully")
        db_connection.close()
        return True
    except Exception as e:
        print(f"\n[ERROR] Failed to connect directly to database '{db_name}': {e}")
        return False

if __name__ == "__main__":
    test_mysql_connection()
