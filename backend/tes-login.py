import requests

API_KEY = "AIzaSyCI_WBb-uuCcmLnX1HKqDNUGtSSCSO5IWg"
BASE_URL = "http://localhost:8000"


def sign_up(email, password):
    r = requests.post(
        f"https://identitytoolkit.googleapis.com/v1/accounts:signUp?key={API_KEY}",
        json={"email": email, "password": password, "returnSecureToken": True},
    )
    r.raise_for_status()
    return r.json()


def sign_in(email, password):
    r = requests.post(
        f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={API_KEY}",
        json={"email": email, "password": password, "returnSecureToken": True},
    )
    r.raise_for_status()
    return r.json()


def test_login_flow():
    email = "test@savebite.com"
    password = "password123"

    # 1. Sign up / sign in di Firebase Auth
    try:
        auth_data = sign_up(email, password)
    except requests.HTTPError:
        auth_data = sign_in(email, password)

    uid = auth_data["localId"]
    id_token = auth_data["idToken"]
    print(f"✅ Firebase Auth OK. uid={uid}")

    # 2. Register ke Firestore — endpoint /users/register, WAJIB Bearer token
    r = requests.post(
        f"{BASE_URL}/users/register",
        headers={"Authorization": f"Bearer {id_token}"},
        json={
            "display_name": "Test User",
            "role": "consumer",
        },
    )
    if r.status_code == 201:
        print(f"✅ POST /users/register OK: {r.json()}")
    elif r.status_code == 409:
        print("⚠️  User sudah terdaftar di Firestore, skip")
    else:
        print(f"❌ POST /users/register gagal: {r.status_code} {r.text}")
        return

    # 3. GET /users/me dengan token valid
    r = requests.get(
        f"{BASE_URL}/users/me",
        headers={"Authorization": f"Bearer {id_token}"},
    )
    if r.status_code == 200:
        print(f"✅ GET /users/me OK: {r.json()}")
    else:
        print(f"❌ GET /users/me gagal: {r.status_code} {r.text}")

    # 4. Tanpa token → 401
    r = requests.get(f"{BASE_URL}/users/me")
    assert r.status_code == 401, f"Expected 401, got {r.status_code}"
    print("✅ Tanpa token → 401 OK")

    # 5. Token ngawur → 401
    r = requests.get(
        f"{BASE_URL}/users/me",
        headers={"Authorization": "Bearer ngawur"},
    )
    assert r.status_code == 401, f"Expected 401, got {r.status_code}"
    print("✅ Token ngawur → 401 OK")


if __name__ == "__main__":
    test_login_flow()