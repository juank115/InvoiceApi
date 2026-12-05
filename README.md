# InvoiceAPI

API REST para la gestión de facturas desarrollada en Python con FastAPI. Permite crear facturas, consultarlas por ID y buscarlas por nombre de cliente. Toda la comunicación con SQL Server se realiza mediante stored procedures con pyodbc, y los endpoints están protegidos con autenticación por API Key.

## Requisitos

- Python 3.11+
- SQL Server o SQL Server Express
- ODBC Driver 17 for SQL Server

## Instalación

```bash
pip install -r requirements.txt
```

## Configuración

Copia `.env.example` a `.env` y edita los valores:

```bash
cp .env.example .env
```

```env
DATABASE_URL=DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost\SQLEXPRESS;DATABASE=InvoiceDB;Trusted_Connection=yes;
API_KEY=your-secret-api-key-here
```

`API_KEY` es obligatoria (mínimo 16 caracteres); la API no arranca sin ella. Genera una con
`python -c "import secrets; print(secrets.token_urlsafe(32))"`.

Ejecuta `SQL/setup.sql` en SQL Server Management Studio para crear la base de datos y los stored procedures.

## Ejecutar

```bash
uvicorn main:app --reload --port 5000
```

Swagger disponible en: `http://localhost:5000/docs`

## Endpoints

| Método | Ruta                              | Descripción            |
|--------|-----------------------------------|------------------------|
| POST   | `/invoice`                        | Crear factura          |
| GET    | `/invoice/{id}`                   | Obtener factura por ID |
| GET    | `/invoice/search?client={nombre}` | Buscar por cliente     |

Header requerido: `X-API-Key: tu_clave_secreta`
