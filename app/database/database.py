from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:rohit1234@localhost:5432/authhub_db"

#create_engine is used to create a connection to the database using the provided DATABASE_URL.  used to manage 
# connections to the database. responsible for establishing and maintaining connections,
#  executing SQL statements, and managing transactions.
engine= create_engine(DATABASE_URL)

#sessionmaker is a factory function that creates a new Session class, which is used to interact with the database.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#declarative_base is a function that returns a new base class from which all mapped classes should inherit.
# used to define the structure of the database tables and their relationships.
Base = declarative_base()