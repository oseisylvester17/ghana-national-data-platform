
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Load database credentials from .env
load_dotenv()

# Read database settings
connection_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

# Create the database engine
engine = create_engine(connection_url)

# Test the connection
try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))

        print("Successfully connected to PostgreSQL!")
        print(result.scalar())

except Exception as error:
    print("Database connection failed.")
    print(error)

finally:
    engine.dispose()
