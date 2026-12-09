# Example vehicle information
vehicle_data = {
    "make": "Toyota",
    "model": "Yaris",
    "year": 2014,
    "registration": "141-D-12345",
    "vin": "",
    "current_mileage": 125000
}


# Test adding a vehicle
def test_create_vehicle(client):

    response = client.post("/vehicles", json=vehicle_data)

    assert response.status_code == 201

    data = response.json()

    assert data["make"] == "Toyota"
    assert data["model"] == "Yaris"
    assert data["year"] == 2014
    assert "id" in data


# Test getting all vehicles
def test_get_vehicles(client):

    client.post("/vehicles", json=vehicle_data)

    response = client.get("/vehicles")

    assert response.status_code == 200
    assert len(response.json()) == 1


# Test getting one vehicle
def test_get_vehicle(client):

    response = client.post("/vehicles", json=vehicle_data)

    vehicle_id = response.json()["id"]

    response = client.get(f"/vehicles/{vehicle_id}")

    assert response.status_code == 200
    assert response.json()["make"] == "Toyota"


# Test updating a vehicle
def test_update_vehicle(client):

    response = client.post("/vehicles", json=vehicle_data)

    vehicle_id = response.json()["id"]

    updated_vehicle = vehicle_data.copy()
    updated_vehicle["current_mileage"] = 130000

    response = client.put(
        f"/vehicles/{vehicle_id}",
        json=updated_vehicle
    )

    assert response.status_code == 200
    assert response.json()["current_mileage"] == 130000


# Test deleting a vehicle
def test_delete_vehicle(client):

    response = client.post("/vehicles", json=vehicle_data)

    vehicle_id = response.json()["id"]

    response = client.delete(f"/vehicles/{vehicle_id}")

    assert response.status_code == 200

    response = client.get(f"/vehicles/{vehicle_id}")

    assert response.status_code == 404


# Test requesting a vehicle that does not exist
def test_vehicle_not_found(client):

    response = client.get("/vehicles/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Vehicle not found"