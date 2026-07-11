from pathlib import Path
from dotenv import load_dotenv
import os

# Carga el archivo .env
BASE_DIR = Path(__file__).resolve().parents[3]
load_dotenv(BASE_DIR / "backend" / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")