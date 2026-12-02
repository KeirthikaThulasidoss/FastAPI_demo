from fastapi import FastAPI
from FastAPI_demo.model import Product

app = FastAPI()

@app.get("/")
def greet():
    return "Welcome to the learning platform!"

products = [ 
    Product( id= 1, name= 'phone', description= 'budget phone', price= 500.0, quantity= 10),
    Product( id= 2, name= 'laptop', description= 'gaming laptop', price= 1500.0, quantity= 5),
    Product( id= 3, name= 'mouse', description= 'wired', price= 5800.0, quantity= 8),
    Product( id= 4, name= 'keyword', description= 'bluetooth keyword', price= 1900.0, quantity= 6)
]

@app.get("/products")
def get_all_products():
    return products

@app.get("/product/{id}")
def get_product(id: int):
    for product in products:
        if product.id == id:
            return product

    return {"message": "Product not found"}
