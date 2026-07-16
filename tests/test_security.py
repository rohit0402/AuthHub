from app.core.security import hash_password,verify_password


# adding test_ prefix is convection else pytest will ignore this
# writing assert because bcrypt use random salt so we test hashed password should  not equal to plain password
def test_hash_password():
    password="password"
    hashed_password=hash_password(password)
    assert hashed_password != password

def test_verify_password():
    password="password" 
    hashed_password=hash_password(password)
    assert verify_password(password,hashed_password)

def test_verify_wrong_password():
    password="password" 
    hashed_password=hash_password(password) 
    assert not verify_password("wrong_password",hashed_password)

def test_hash_password_not_empty():
    password=""
    hashed_password=hash_password(password)
    assert len(hashed_password)>0

def test_password_is_different_each_time():
    password="password"
    hashed_password=hash_password(password)
    hashed_password_2=hash_password(password)
    assert hashed_password != hashed_password_2