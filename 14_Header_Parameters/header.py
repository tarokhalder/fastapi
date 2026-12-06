from fastapi import FastAPI , Header

app = FastAPI()

@app.get("/items")

def get_items(user_agent: str | None = Header(default=None)):
    return {
        "user_agent": user_agent
    }
    
