import pyotp
import base64
from pathlib import Path
from datetime import datetime

SEED_FILE = Path("/data/seed.txt")
CRON_LOG = Path("/cron/last_code.txt")

def hex_to_base32(hex_seed: str) -> str:
    raw_bytes = bytes.fromhex(hex_seed)
    return base64.b32encode(raw_bytes).decode("utf-8")

def generate_totp():
    if not SEED_FILE.exists():
        CRON_LOG.write_text(f"{datetime.utcnow()} UTC - Seed not found\n")
        return

    hex_seed = SEED_FILE.read_text().strip()
    base32_seed = hex_to_base32(hex_seed)
    totp = pyotp.TOTP(base32_seed, digits=6, interval=30)
    code = totp.now()
    CRON_LOG.write_text(f"{datetime.utcnow()} UTC - 2FA Code: {code}\n")

if __name__ == "__main__":
    generate_totp()
