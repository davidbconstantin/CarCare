import type {
    Vehicle,
    VehicleData,
    MaintenanceRecord,
    MaintenanceData
} from './types';


// Backend API address
const API = 'http://localhost:8000';


// Get all vehicles
export async function getVehicles(): Promise<Vehicle[]> {

    const response = await fetch(`${API}/vehicles`);

    if (!response.ok) {
        throw new Error('Could not load vehicles');
    }

    return response.json();
}


// Add a new vehicle
export async function addVehicle(vehicle: VehicleData) {

    const response = await fetch(`${API}/vehicles`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(vehicle)
    });

    if (!response.ok) {
        throw new Error('Could not add vehicle');
    }

    return response.json();
}


// Update a vehicle
export async function updateVehicle(
    id: number,
    vehicle: VehicleData
) {

    const response = await fetch(`${API}/vehicles/${id}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(vehicle)
    });

    if (!response.ok) {
        throw new Error('Could not update vehicle');
    }

    return response.json();
}


// Delete a vehicle
export async function deleteVehicle(id: number) {

    const response = await fetch(`${API}/vehicles/${id}`, {
        method: 'DELETE'
    });

    if (!response.ok) {
        throw new Error('Could not delete vehicle');
    }

    return response.json();
}


// Get maintenance records
export async function getRecords(
    vehicleId?: number
): Promise<MaintenanceRecord[]> {

    let url = `${API}/records`;

    // Filter records if a vehicle is selected
    if (vehicleId !== undefined) {
        url = `${API}/records?vehicle_id=${vehicleId}`;
    }

    const response = await fetch(url);

    if (!response.ok) {
        throw new Error('Could not load maintenance records');
    }

    return response.json();
}


// Add a maintenance record
export async function addRecord(record: MaintenanceData) {

    const response = await fetch(`${API}/records`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(record)
    });

    if (!response.ok) {
        throw new Error('Could not add maintenance record');
    }

    return response.json();
}


// Update a maintenance record
export async function updateRecord(
    id: number,
    record: MaintenanceData
) {

    const response = await fetch(`${API}/records/${id}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(record)
    });

    if (!response.ok) {
        throw new Error('Could not update maintenance record');
    }

    return response.json();
}


// Delete a maintenance record
export async function deleteRecord(id: number) {

    const response = await fetch(`${API}/records/${id}`, {
        method: 'DELETE'
    });

    if (!response.ok) {
        throw new Error('Could not delete maintenance record');
    }

    return response.json();
}