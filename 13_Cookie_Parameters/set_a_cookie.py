from fastapi import FastAPI , Response

app = FastAPI()

@app.post("/login")

async def login(response : Response):
    response.set_cookie(key="session_id", value="abc123")
    return {"message": "Login successful"}
