# Test account information
account = {
    "email": "user@example.com",
    "password": "TestingPassword2026!"
}


# Test successful registration
def test_registration(anonymous_client):

    response = anonymous_client.post(
        "/auth/register",
        json=account
    )

    assert response.status_code == 201
    assert response.json()["email"] == account["email"]
    assert "password_hash" not in response.json()


# Test duplicate registration
def test_duplicate_registration(anonymous_client):

    anonymous_client.post("/auth/register", json=account)

    response = anonymous_client.post(
        "/auth/register",
        json=account
    )

    assert response.status_code == 409


# Test successful login
def test_login(anonymous_client):

    anonymous_client.post("/auth/register", json=account)

    response = anonymous_client.post(
        "/auth/login",
        json=account
    )

    assert response.status_code == 200
    assert "access_token" in response.json()


# Test incorrect password
def test_invalid_login(anonymous_client):

    anonymous_client.post("/auth/register", json=account)

    response = anonymous_client.post(
        "/auth/login",
        json={
            "email": account["email"],
            "password": "IncorrectPassword"
        }
    )

    assert response.status_code == 401


# Test access without authentication
def test_unauthorised_access(anonymous_client):

    response = anonymous_client.get("/vehicles")

    assert response.status_code == 401


# Test access with an invalid token
def test_invalid_token(anonymous_client):

    response = anonymous_client.get(
        "/vehicles",
        headers={"Authorization": "Bearer invalid-token"}
    )

    assert response.status_code == 401


# Test authenticated user information
def test_current_user(client):

    response = client.get("/auth/me")

    assert response.status_code == 200
    assert response.json()["email"] == "testing@example.com"