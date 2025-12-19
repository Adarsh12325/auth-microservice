import requests

INSTRUCTOR_API_URL = "https://eajeyq4r3zljoq4rpovy2nthda0vtjqf.lambda-url.ap-south-1.on.aws/"
PUBLIC_KEY_PATH = "../keys/student_public.pem"

# IMPORTANT: update these values correctly
STUDENT_ID = "23P31A4402"
GITHUB_REPO_URL = "https://github.com/your-username/your-repo-name"

def get_encrypted_seed():
    with open(PUBLIC_KEY_PATH, "r") as f:
        public_key = f.read()

    response = requests.post(
        INSTRUCTOR_API_URL,
        headers={"Content-Type": "application/json"},
        json={
            "student_id": STUDENT_ID,
            "github_repo_url": GITHUB_REPO_URL,
            "public_key": public_key
        },
        timeout=10
    )

    if response.status_code != 200:
        print("Status code:", response.status_code)
        print("Response text:", response.text)
        return None

    return response.json()

if __name__ == "__main__":
    result = get_encrypted_seed()
    print(result)
