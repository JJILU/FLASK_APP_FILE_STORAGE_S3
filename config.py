import os
from dotenv import load_dotenv


load_dotenv()

class Config:
    DB_NAME = os.getenv("POSTGRESQL_DATABASE_NAME")
    DB_USER = os.getenv("POSTGRESQL_DATABASE_USER")
    DB_PASSWORD = os.getenv("POSTGRESQL_DATABASE_PASSWORD")
    DB_HOST = os.getenv("POSTGRESQL_DATABASE_HOST")
    DB_PORT = os.getenv("POSTGRESQL_DATABASE_PORT","5432")


    # DB_NAME = os.getenv("MYSQL_DATABASE_NAME")
    # DB_USER = os.getenv("MYSQL_DATABASE_USER")
    # DB_PASSWORD = os.getenv("MYSQL_DATABASE_PASSWORD")
    # DB_HOST = os.getenv("MYSQL_DATABASE_HOST")
    # DB_PORT = os.getenv("MYSQL_DATABASE_PORT", "3306")




