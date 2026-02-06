from fastapi import FastAPI

app = FastAPI(title="Dealership Management System")

@app.get("/")
def home():
    return {"message": "DMS is running"}
