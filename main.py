from fastapi import FastAPI
from models import Product



app=FastAPI()


@app.get("/")
def Greet():
    return "Welcome to Learnings"

products=[
    Product(id=1,name="Laptop",description="Lenovo Thinkpad",price=75000.0,quantity=5),
    Product(id=2,name="Mobile",description="Iphone 14",price=90000.0,quantity=10),
    Product(id=3,name="Tablet",description="Samsung Galaxy Tab",price=45000.0,quantity=15),
    Product(id=4,name="Monitor",description="Dell 24 inch",price=15000.0,quantity=8)

]


@app.get("/products")
def get_all_products():
    return products

@app.get("/products/{id}")
def get_product_by_id(id:int):
    for product  in products:
        if product.id==id:
            return product
    return "product not found"

@app.post("/product")
def add_product(product:Product):
    products.append(product)
    return product

@app.put("/products")
def update_product(id:int, product:Product):
    for i  in range(len(products)):
        if products[i].id==id:
            products[i]=product
            return "produc updated successfully"
    return "product not found"

@app.delete("/products")
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id==id:
            del products[i]
            return "product deleted successfully"
    return "product not found"