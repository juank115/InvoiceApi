import os
from dotenv import load_dotenv

load_dotenv()

CADENA_CONEXION = os.getenv(
    "DATABASE_URL",
    "DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost\\SQLEXPRESS;DATABASE=InvoiceDB;Trusted_Connection=yes;"
)
API_KEY = os.getenv("API_KEY", "mi-clave-super-secreta-2026")
