from app import create_app
from extensions import db
import pymysql
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from urllib.parse import urlparse

# Get URI from Flask
flask_app = create_app()
uri = flask_app.config['SQLALCHEMY_DATABASE_URI']


# print("Database URI:", flask_app.config['SQLALCHEMY_DATABASE_URI'])


def create_database_if_not_exists():
    parsed = urlparse(uri)

    db_name = parsed.path.lstrip('/')
    user = parsed.username
    password = parsed.password
    host = parsed.hostname
    port = parsed.port

    if uri.startswith("mysql"):
        # ---- MySQL ----
        conn = pymysql.connect(user=user, password=password, host=host, port=port or 3306)
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        print(f"MySQL database '{db_name}' is ready!")
        cursor.close()
        conn.close()

    elif uri.startswith("postgresql"):
        # ---- PostgreSQL ----
        conn = psycopg2.connect(user=user, password=password, host=host, dbname="postgres", port=port or 5432)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()

        cursor.execute(f"SELECT 1 FROM pg_database WHERE datname = '{db_name}';")
        if not cursor.fetchone():
            cursor.execute(f'CREATE DATABASE {db_name}')
            print(f"PostgreSQL database '{db_name}' created successfully!")
        else:
            print(f"PostgreSQL database '{db_name}' already exists.")

        cursor.close()
        conn.close()

if __name__ == "__main__":
    create_database_if_not_exists()

    with flask_app.app_context():
        db.create_all()
        print("Tables are ready!")

    flask_app.run(debug=True, port=5001)
