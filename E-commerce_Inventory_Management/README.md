# E-commerce Inventory Management API

## Running the Server

### On Windows:
Double-click `run_server.bat` or run:
```bash
./run_server.bat
```

### On macOS/Linux:
```bash
chmod +x run_server.sh
./run_server.sh
```

### Or manually (from this directory):
```bash
python main.py
```

Once running, access the API:
- **API Base**: http://127.0.0.1:8000
- **Interactive Docs**: http://127.0.0.1:8000/docs
- **Health Check**: http://127.0.0.1:8000/health

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure `.env` file exists in `inventory_api/` with database credentials:
```
DATABASE_URL=postgresql+psycopg://postgres:654123@localhost:5432/ecommerce_db
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

3. Start the server using one of the methods above
