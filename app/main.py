from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from crypto_decrypt import decrypt_seed
import os

app = FastAPI()

SEED_FILE_PATH = "../data/seed.txt"

class EncryptedSeed(BaseModel):
    encrypted_seed: str

@app.get("/")
def home():
    return {"message": "Auth service is running"}

@app.post("/decrypt-seed")
def decrypt_seed_api(payload: EncryptedSeed):
    try:
        # Decrypt the seed
        seed = decrypt_seed(payload.encrypted_seed)

        # Make sure data folder exists
        os.makedirs("../data", exist_ok=True)

        # Save seed persistently
        with open(SEED_FILE_PATH, "w") as f:
            f.write(seed)

        return {"status": "ok"}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Decryption failed"
        )
import pyotp
import base64
import time
from pathlib import Path

SEED_FILE_PATH = "../data/seed.txt"

def hex_to_base32(hex_seed: str) -> str:
    raw_bytes = bytes.fromhex(hex_seed)
    return base64.b32encode(raw_bytes).decode("utf-8")

@app.get("/generate-2fa")
def generate_2fa():
    seed_path = Path(SEED_FILE_PATH)
    if not seed_path.exists():
        raise HTTPException(status_code=500, detail="Seed not available")

    hex_seed = seed_path.read_text().strip()
    base32_seed = hex_to_base32(hex_seed)
    totp = pyotp.TOTP(base32_seed, digits=6, interval=30)
    code = totp.now()
    valid_for = 30 - (int(time.time()) % 30)
    return {"code": code, "valid_for": valid_for}

from pydantic import BaseModel

class VerifyCode(BaseModel):
    code: str

@app.post("/verify-2fa")
def verify_2fa(payload: VerifyCode):
    seed_path = Path(SEED_FILE_PATH)
    if not seed_path.exists():
        raise HTTPException(status_code=500, detail="Seed not available")
    if not payload.code:
        raise HTTPException(status_code=400, detail="Code is required")

    hex_seed = seed_path.read_text().strip()
    base32_seed = hex_to_base32(hex_seed)
    totp = pyotp.TOTP(base32_seed, digits=6, interval=30)
    valid = totp.verify(payload.code, valid_window=1)  # ±30 sec tolerance
    return {"valid": valid}
