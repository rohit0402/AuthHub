from fastapi import FastAPI

from app.routers import users

# writing title and version of the app to be displayed in the docs
app=FastAPI(
    title="AuthHub",
    version="1.0.0",
)

app.include_router(users.router)

# @ is decorator which is used to define the route for the function below it. In this case, it defines the route for the home function, which will be accessible at the root URL ("/") of the application. When a GET request is made to this URL, the home function will be executed and return a JSON response with a welcome message.
@app.get("/")
def home():
    return{
        "message":" Welcome to AuthHub"
    }