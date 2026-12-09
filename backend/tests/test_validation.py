# Example valid vehicle information
vehicle_data = {
    "make": "Toyota",
    "model": "Yaris",
    "year": 2014,
    "registration": "141-D-12345",
    "vin": "",
    "current_mileage": 125000
}


# Test an empty vehicle make
def test_empty_make(client):

    vehicle = vehicle_data.copy()
    vehicle["make"] = ""

    response = client.post("/vehicles", json=vehicle)

    assert response.status_code == 422


# Test an empty vehicle model
def test_empty_model(client):

    vehicle = vehicle_data.copy()
    vehicle["model"] = ""

    response = client.post("/vehicles", json=vehicle)

    assert response.status_code == 422


# Test an invalid vehicle year
def test_invalid_year(client):

    vehicle = vehicle_data.copy()
    vehicle["year"] = 1800

    response = client.post("/vehicles", json=vehicle)

    assert response.status_code == 422


# Test negative vehicle mileage
def test_negative_vehicle_mileage(client):

    vehicle = vehicle_data.copy()
    vehicle["current_mileage"] = -500

    response = client.post("/vehicles", json=vehicle)

    assert response.status_code == 422


# Test an empty registration number
def test_empty_registration(client):

    vehicle = vehicle_data.copy()
    vehicle["registration"] = ""

    response = client.post("/vehicles", json=vehicle)

    assert response.status_code == 422


# Test a VIN that is too long
def test_invalid_vin(client):

    vehicle = vehicle_data.copy()
    vehicle["vin"] = "123456789012345678"

    response = client.post("/vehicles", json=vehicle)

    assert response.status_code == 422


# Create valid maintenance information for testing
def create_maintenance_data(client):

    response = client.post("/vehicles", json=vehicle_data)

    assert response.status_code == 201

    vehicle_id = response.json()["id"]

    record = {
        "vehicle_id": vehicle_id,
        "service_type": "Oil Change",
        "service_date": "2026-12-01",
        "mileage": 120000,
        "cost": 85.00,
        "notes": "Oil and filter replaced"
    }

    return record


# Test negative maintenance costs
def test_negative_cost(client):

    record = create_maintenance_data(client)
    record["cost"] = -100

    response = client.post("/records", json=record)

    assert response.status_code == 422


# Test negative maintenance mileage
def test_negative_record_mileage(client):

    record = create_maintenance_data(client)
    record["mileage"] = -1000

    response = client.post("/records", json=record)

    assert response.status_code == 422


# Test an empty service type
def test_empty_service_type(client):

    record = create_maintenance_data(client)
    record["service_type"] = ""

    response = client.post("/records", json=record)

    assert response.status_code == 422


# Test an invalid service date
def test_invalid_service_date(client):

    record = create_maintenance_data(client)
    record["service_date"] = "2026-15-40"

    response = client.post("/records", json=record)

    assert response.status_code == 422