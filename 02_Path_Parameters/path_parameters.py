from fastapi import FastAPI

app = FastAPI()

@app.get('/')

def root():
    return "This is a Profile Page"

@app.get('profile/{user_name}')

def find_profile(user_name:str):
    return {
        'username' : username
    }

@app.get('/products/{product_id}')
def find_product(product_id : int):
    return {
        "product_id" : product_id
    }
