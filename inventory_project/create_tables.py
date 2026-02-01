import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from models import Base

# Load .env variables
load_dotenv()

DB_URL = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@" \
         f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"

# Create engine
engine = create_engine(DB_URL, echo=True)

# Create all tables
print("Creating tables...")
Base.metadata.create_all(engine)
print("Tables created successfully!")

