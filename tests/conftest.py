import pytest 
from fastapi.testclient import TestClient
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

from app.main import app
from app.database.database import Base
from app.database.dependencies import get_db

SQLALCHEMY_DATABASE_URL="sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL,connect_args={"check_same_thread":False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    """provide database for testing"""

    db=TestingSessionLocal()
    try:
        yield db
    finally:    
        db.close()


# override get_db function to use the TestingSessionLocal
app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(autouse=True)
def clean_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield

@pytest.fixture
def db():
    db=TestingSessionLocal()
    try:
        yield db
    finally:    
        db.close()

@pytest.fixture
def client():

    """This fixture is used to create a TestClient object 
    that can be used to make HTTP requests to the application."""

    return TestClient(app)
