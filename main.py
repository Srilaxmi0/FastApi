from fastapi import Depends,FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import SessionLocal,engine
import database_models
from sqlalchemy.orm import Session



app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]

)
database_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def Greet():
    return "Welcome to Learnings"

products=[
    Product(id=1,name="Laptop",description="Lenovo Thinkpad",price=75000.0,quantity=5),
    Product(id=2,name="Mobile",description="Iphone 14",price=90000.0,quantity=10),
    Product(id=3,name="Tablet",description="Samsung Galaxy Tab",price=45000.0,quantity=15),
    Product(id=4,name="Monitor",description="Dell 24 inch",price=15000.0,quantity=8)

]

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db=SessionLocal()

    count=db.query(database_models.Product).count()
    if count==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
    db.commit()




    
init_db()


@app.get("/products")
def get_all_products(db:Session=Depends(get_db)):
    db_products=db.query(database_models.Product).all()
    return db_products
   # db.query()

    return products

@app.get("/products/{id}")
def get_product_by_id(id:int, db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
            return db_product
    return "product not found"

@app.post("/products")
def add_product(product:Product,db:Session=Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id:int, product:Product,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "product Updated Successfully"
    else:
        return "product not found"

@app.delete("/products/{id}")
def delete_product(id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product Deleted Successfully"
    else:
          return "product not found"

    
  