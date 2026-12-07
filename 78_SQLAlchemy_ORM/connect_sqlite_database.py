from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi import FastAPI ,Depends


engine = create_engine(
    "sqlite:///./databases.db",
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()   

app = FastAPI()

@app.get("/check")

def check(db = Depends(get_db)):
    return {
        "message" : "Database setup sucessfull"
    }
