# Create a vehicle for the maintenance tests
def create_test_vehicle(client):

    vehicle = {
        "make": "Toyota",
        "model": "Yaris",
        "year": 2014,
        "registration": "141-D-12345",
        "vin": "",
        "current_mileage": 125000
    }

    response = client.post("/vehicles", json=vehicle)

    assert response.status_code == 201

    return response.json()["id"]


# Create example maintenance information
def create_record_data(vehicle_id):

    record = {
        "vehicle_id": vehicle_id,
        "service_type": "Oil Change",
        "service_date": "2026-12-01",
        "mileage": 120000,
        "cost": 85.00,
        "notes": "Oil and filter replaced"
    }

    return record


# Test adding a maintenance record
def test_create_record(client):

    vehicle_id = create_test_vehicle(client)

    record = create_record_data(vehicle_id)

    response = client.post("/records", json=record)

    assert response.status_code == 201
    assert response.json()["service_type"] == "Oil Change"
    assert response.json()["cost"] == 85.00


# Test getting all maintenance records
def test_get_records(client):

    vehicle_id = create_test_vehicle(client)

    record = create_record_data(vehicle_id)

    client.post("/records", json=record)

    response = client.get("/records")

    assert response.status_code == 200
    assert len(response.json()) == 1


# Test getting one maintenance record
def test_get_record(client):

    vehicle_id = create_test_vehicle(client)

    record = create_record_data(vehicle_id)

    response = client.post("/records", json=record)

    record_id = response.json()["id"]

    response = client.get(f"/records/{record_id}")

    assert response.status_code == 200
    assert response.json()["service_type"] == "Oil Change"


# Test updating a maintenance record
def test_update_record(client):

    vehicle_id = create_test_vehicle(client)

    record = create_record_data(vehicle_id)

    response = client.post("/records", json=record)

    record_id = response.json()["id"]

    record["cost"] = 100.00
    record["notes"] = "Updated maintenance cost"

    response = client.put(
        f"/records/{record_id}",
        json=record
    )

    assert response.status_code == 200
    assert response.json()["cost"] == 100.00


# Test deleting a maintenance record
def test_delete_record(client):

    vehicle_id = create_test_vehicle(client)

    record = create_record_data(vehicle_id)

    response = client.post("/records", json=record)

    record_id = response.json()["id"]

    response = client.delete(f"/records/{record_id}")

    assert response.status_code == 200

    response = client.get(f"/records/{record_id}")

    assert response.status_code == 404


# Test filtering maintenance records by vehicle
def test_filter_records(client):

    first_vehicle = create_test_vehicle(client)
    second_vehicle = create_test_vehicle(client)

    first_record = create_record_data(first_vehicle)
    second_record = create_record_data(second_vehicle)

    client.post("/records", json=first_record)
    client.post("/records", json=second_record)

    response = client.get(
        f"/records?vehicle_id={first_vehicle}"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["vehicle_id"] == first_vehicle


# Test adding a record to a vehicle that does not exist
def test_invalid_vehicle(client):

    record = create_record_data(9999)

    response = client.post("/records", json=record)

    assert response.status_code == 404


# Test deleting a vehicle and its maintenance records
def test_cascade_delete(client):

    vehicle_id = create_test_vehicle(client)

    record = create_record_data(vehicle_id)

    response = client.post("/records", json=record)

    record_id = response.json()["id"]

    response = client.delete(f"/vehicles/{vehicle_id}")

    assert response.status_code == 200

    response = client.get(f"/records/{record_id}")

    assert response.status_code == 404