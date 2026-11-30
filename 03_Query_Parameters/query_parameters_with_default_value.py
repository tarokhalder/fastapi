from fastapi import FastAPI

app = FastAPI()

@app.get('/')

def root():
    return "Welcome to fastapi"

@app.get("/profile")

def find_profile(profile : str = None):
    return {
        'name' : profile
    }

@app.get("/products")
def find_product(product : int = None):
    return {
        'product' : product
    }    
