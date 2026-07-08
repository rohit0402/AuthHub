from app.database.database import SessionLocal


#get_db() is a function that provides a database session to be used in the application. 
# It creates a new session using the SessionLocal class, which is a factory for creating database sessions. 
# The function uses a try-finally block to ensure that the session is properly closed after it is used, preventing any 
# potential resource leaks. The yield statement allows the function to be used as a dependency in FastAPI routes, 
# providing a session to the route handler while ensuring that the session is closed after the request is processed.
#instead of yield if we return then db will never close and it will create a memory leak. 
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()