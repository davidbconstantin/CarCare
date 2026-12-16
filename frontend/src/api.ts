import type {
    Vehicle,
    VehicleData,
    MaintenanceRecord,
    MaintenanceData,
    User,
    LoginData,
    TokenResponse
} from './types';

// Get the API address based on the environment
const API = import.meta.env.VITE_API_URL ||
    (import.meta.env.PROD
        ? '/api'
        : 'http://localhost:8000');
    
// Store the token while the application is open
let token = '';

import type { VehicleInsights } from './types';

export function setToken(value: string) {
    token = value;
}

// Add authentication to API requests
function getHeaders() {
    return {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
    };
}

// Register a new user
export async function registerUser(data: LoginData): Promise<User> {
    const response = await fetch(`${API}/auth/register`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    });

    if (!response.ok) {
        throw new Error('Registration failed');
    }

    return response.json();
}

// Log in to an existing account
export async function loginUser(data: LoginData): Promise<TokenResponse> {
    const response = await fetch(`${API}/auth/login`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    });

    if (!response.ok) {
        throw new Error('Login failed');
    }

    return response.json();
}

// Get the logged in user
export async function getCurrentUser(): Promise<User> {
    const response = await fetch(`${API}/auth/me`, {
        headers: getHeaders()
    });

    if (!response.ok) {
        throw new Error('Authentication failed');
    }

    return response.json();
}

// Get the user's vehicles
export async function getVehicles(): Promise<Vehicle[]> {
    const response = await fetch(`${API}/vehicles`, {
        headers: getHeaders()
    });

    if (!response.ok) {
        throw new Error('Could not load vehicles');
    }

    return response.json();
}

// Add a vehicle
export async function addVehicle(vehicle: VehicleData) {
    const response = await fetch(`${API}/vehicles`, {
        method: 'POST',
        headers: getHeaders(),
        body: JSON.stringify(vehicle)
    });

    if (!response.ok) {
        throw new Error('Could not add vehicle');
    }

    return response.json();
}

// Update a vehicle
export async function updateVehicle(id: number, vehicle: VehicleData) {
    const response = await fetch(`${API}/vehicles/${id}`, {
        method: 'PUT',
        headers: getHeaders(),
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
        method: 'DELETE',
        headers: getHeaders()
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

    if (vehicleId !== undefined) {
        url += `?vehicle_id=${vehicleId}`;
    }

    const response = await fetch(url, {
        headers: getHeaders()
    });

    if (!response.ok) {
        throw new Error('Could not load records');
    }

    return response.json();
}

// Add a maintenance record
export async function addRecord(record: MaintenanceData) {
    const response = await fetch(`${API}/records`, {
        method: 'POST',
        headers: getHeaders(),
        body: JSON.stringify(record)
    });

    if (!response.ok) {
        throw new Error('Could not add record');
    }

    return response.json();
}

// Update a maintenance record
export async function updateRecord(id: number, record: MaintenanceData) {
    const response = await fetch(`${API}/records/${id}`, {
        method: 'PUT',
        headers: getHeaders(),
        body: JSON.stringify(record)
    });

    if (!response.ok) {
        throw new Error('Could not update record');
    }

    return response.json();
}

// Delete a maintenance record
export async function deleteRecord(id: number) {
    const response = await fetch(`${API}/records/${id}`, {
        method: 'DELETE',
        headers: getHeaders()
    });

    if (!response.ok) {
        throw new Error('Could not delete record');
    }

    return response.json();
}

// Retrieve maintenance predictions for a vehicle
export async function getVehicleInsights(
    id: number
): Promise<VehicleInsights> {

    const response = await fetch(
        `${API}/vehicles/${id}/insights`,
        {
            headers: getHeaders()
        }
    );

    if (!response.ok) {
        throw new Error('Failed to retrieve vehicle insights');
    }

    return response.json();
}