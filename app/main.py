from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def home():
    return {
        "message": "backend"
    }

@app.get("/about")
def about():
    return {
        "developer": "Rohit",
        "email": "test123sonar@gmail.com"
    }