from fastapi import FastAPI, Header

app = FastAPI()

@app.get("/headers/")
def get_headers(
    user_agent: str | None = Header(default=None),
    accept: str | None = Header(default=None),
    accept_language: str | None = Header(default=None),
    accept_encoding: str | None = Header(default=None),
    ):
    return {
        "user_agent": user_agent,
        "accept": accept,
        "accept_language": accept_language,
        "accept_encoding": accept_encoding
    }
