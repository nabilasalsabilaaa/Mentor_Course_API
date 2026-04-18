from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError

SECRET_KEY = "secret123"
ALGORITHM = "HS256"

security = HTTPBearer()

def get_current_user(token: HTTPAuthorizationCredentials = Depends(security)):
    try:
        print("TOKEN MASUK:", token.credentials)  # 👈 debug
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        print("PAYLOAD:", payload)  # 👈 debug
        return payload
    except JWTError as e:
        print("ERROR JWT:", e)
        raise HTTPException(status_code=401, detail="Token tidak valid")