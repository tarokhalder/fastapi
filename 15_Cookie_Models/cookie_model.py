from fastapi import FastAPI , Cookie , Response
from typing import Annotated
from pydantic import BaseModel

app = FastAPI()

class Cookies(BaseModel):
    name : str
    session_id: str
    theme: str = "light"

@app.post("/login")

async def login(name : str , response : Response):
    response.set_cookie(key="session_id", value="xyz789")
    response.set_cookie(key="name", value=name)
    response.set_cookie(key="theme", value="dark")
    return {"message": "Login done and Cookie set Done"}

@app.get("/items/")
async def read_items(cookies: Annotated[Cookies, Cookie()]):
    if cookies.session_id is None:
        return {"message" : "You have to Login"}
    return {
        "Name" : cookies.name ,
        "Status" : "Log in Sucessfull"
    } 

 
