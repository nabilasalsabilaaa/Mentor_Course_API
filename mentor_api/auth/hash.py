from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    if not isinstance(password, str):
        password = str(password)
    return pwd_context.hash(password[:72])  

def verify_password(plain: str, hashed: str):
    return pwd_context.verify(plain, hashed)