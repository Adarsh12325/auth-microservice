import base64
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization

PRIVATE_KEY_PATH = "../keys/student_private.pem"

def load_private_key():
    with open(PRIVATE_KEY_PATH, "rb") as f:
        return serialization.load_pem_private_key(
            f.read(),
            password=None
        )

def decrypt_seed(encrypted_seed_b64: str) -> str:
    private_key = load_private_key()

    encrypted_bytes = base64.b64decode(encrypted_seed_b64)

    decrypted_bytes = private_key.decrypt(
        encrypted_bytes,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return decrypted_bytes.decode()
if __name__ == "__main__":
    fake_seed = "3132333435363738393031323334353637383930313233343536373839303132"
    print("Fake seed (hex):", fake_seed)
