from sqlalchemy import text

from app.db.session import engine


def check_database_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT DATABASE(), VERSION()")
            )

            database_name, mysql_version = result.fetchone()

            print("Database connection successful!")
            print(f"Database: {database_name}")
            print(f"MySQL version: {mysql_version}")

    except Exception as error:
        print("Database connection failed.")
        print(f"Error: {error}")


if __name__ == "__main__":
    check_database_connection()

    