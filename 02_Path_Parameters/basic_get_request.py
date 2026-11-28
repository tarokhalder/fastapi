from fastapi import FastAPI

app = FastAPI(
    description= "First App"
)

@app.get("/")
def root():
    return {
        "name" : "tarok halder"
    }
