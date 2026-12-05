import os
from dotenv import load_dotenv

load_dotenv()

CADENA_CONEXION = os.getenv(
    "DATABASE_URL",
    "DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost\\SQLEXPRESS;DATABASE=InvoiceDB;Trusted_Connection=yes;"
)
# Sin valor por defecto: una clave escrita en un repo público la conoce cualquiera.
API_KEY = os.getenv("API_KEY", "")
if len(API_KEY) < 16:
    raise RuntimeError(
        "Configura API_KEY (mínimo 16 caracteres) en .env o en el entorno. "
        'Genera una con: python -c "import secrets; print(secrets.token_urlsafe(32))"'
    )
