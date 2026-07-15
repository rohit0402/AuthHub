from fastapi import FastAPI
from app.database.database import Base,engine
from app.models.user import User
from app.routers import users

# writing title and version of the app to be displayed in the docs
app=FastAPI(
    title="AuthHub",
    version="1.0.0",
)



# Create the database tables
# Base.metadata.create_all(bind=engine)

#include_router is a method provided by FastAPI that allows you to include routes from other routers into the
#  main application. In this case, it includes the routes defined in the users router, which is
#  imported from app.routers.users. This allows the application to handle requests related to user operations,
#  such as registration, login, and profile management, by delegating those requests to the appropriate functions 
# defined in the users router.
app.include_router(users.router)

# @ is decorator which is used to define the route for the function below it. In this case, it defines the route for the home function, which will be accessible at the root URL ("/") of the application. When a GET request is made to this URL, the home function will be executed and return a JSON response with a welcome message.
@app.get("/")
def home():
    return{
        "message":" Welcome to AuthHub"
    }