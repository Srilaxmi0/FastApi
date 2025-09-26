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
# macOS/Linux
source myenv/bin/activate


**Install dependencies**

pip install fastapi uvicorn sqlalchemy psycopg2

**
Update database URL in database.py**

**DATABASE_URL = "postgresql://Username:Password@localhost:5432/mydatabase"**


**Run the API**

uvicorn main:app --reload

**Open Swagger docs: http://127.0.0.1:8000/docs
**

**Endpoints
Method	Endpoint	Description**
GET	/	Welcome message
GET	/products	Get all products
GET	/products/{id}	Get product by ID
POST	/products	Add a new product
PUT	/products/{id}	Update a product
DELETE	/products/{id}	Delete a product
Example Product JSON
{
  "name": "Laptop",
  "description": "Lenovo Thinkpad",
  "price": 75000.0,
  "quantity": 5
}
