import pyotp
import base64
from pathlib import Path

SEED_FILE = Path("/data/seed.txt")


def hex_to_base32(hex_seed: str) -> str:
    raw_bytes = bytes.fromhex(hex_seed)
    return base64.b32encode(raw_bytes).decode("utf-8")

def generate_totp():
    hex_seed = SEED_FILE.read_text().strip()
    base32_seed = hex_to_base32(hex_seed)
    totp = pyotp.TOTP(base32_seed, digits=6, interval=30)
    return totp.now()

if __name__ == "__main__":
    print("Your current TOTP code is:")
    print(generate_totp())
