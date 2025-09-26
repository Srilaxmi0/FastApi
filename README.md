**FastAPI Product API**

A simple API for managing products using FastAPI, SQLAlchemy, and PostgreSQL.

**Features**

Add, view, update, and delete products

PostgreSQL database integration

Automatic table creation with SQLAlchemy

**
**Creating  virtual environment:
***
python -m venv myenv
# Windows
myenv\Scripts\activate

**Install dependencies**

pip install fastapi uvicorn sqlalchemy psycopg2

**
Update database URL in database.py**

**DATABASE_URL = "postgresql://Username:Password@localhost:5432/mydatabase"**


**Run the API**

uvicorn main:app --reload


