from fastapi import Header, HTTPException, status
import os

API_KEY = os.getenv("API_KEY", "test-api-key-12345")

def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API Key"
        )
    return x_api_key

