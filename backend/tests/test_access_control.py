# Check that users cannot access another user's data
def test_user_isolation(client):

    # Create a vehicle as the first user
    response = client.post("/vehicles", json={
        "make": "Toyota",
        "model": "Yaris",
        "year": 2014,
        "registration": "141-D-12345",
        "vin": "",
        "current_mileage": 125000
    })

    assert response.status_code == 201

    vehicle_id = response.json()["id"]

    response = client.post("/records", json={
        "vehicle_id": vehicle_id,
        "service_type": "Oil Change",
        "service_date": "2026-12-01",
        "mileage": 120000,
        "cost": 85,
        "notes": "Test record"
    })

    assert response.status_code == 201

    record_id = response.json()["id"]

    # Register a second user
    account = {
        "email": "second@example.com",
        "password": "SecondPassword2026!"
    }

    response = client.post("/auth/register", json=account)

    assert response.status_code == 201

    response = client.post("/auth/login", json=account)

    assert response.status_code == 200

    token = response.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Check that the second user's garage is empty
    response = client.get("/vehicles", headers=headers)

    assert response.status_code == 200
    assert response.json() == []

    response = client.get("/records", headers=headers)

    assert response.status_code == 200
    assert response.json() == []

    # Attempt to access the first user's vehicle
    response = client.get(
        f"/vehicles/{vehicle_id}",
        headers=headers
    )

    assert response.status_code == 404

    # Attempt to access the first user's maintenance record
    response = client.get(
        f"/records/{record_id}",
        headers=headers
    )

    assert response.status_code == 404

    # Attempt to delete the first user's vehicle
    response = client.delete(
        f"/vehicles/{vehicle_id}",
        headers=headers
    )

    assert response.status_code == 404

    # Check that maintenance insights are protected
    response = client.get(
        f"/vehicles/{vehicle_id}/insights",
        headers=headers
    )

    assert response.status_code == 404

    # Confirm the original vehicle still exists
    response = client.get(f"/vehicles/{vehicle_id}")

    assert response.status_code == 200