// Vehicle information
export interface Vehicle {
    id: number;
    make: string;
    model: string;
    year: number;
    registration: string;
    vin: string;
    current_mileage: number;
}

// Information used when adding or editing a vehicle
export interface VehicleData {
    make: string;
    model: string;
    year: number;
    registration: string;
    vin: string;
    current_mileage: number;
}

// Maintenance record information
export interface MaintenanceRecord {
    id: number;
    vehicle_id: number;
    service_type: string;
    service_date: string;
    mileage: number;
    cost: number;
    notes: string;
}

// Information used when adding or editing a record
export interface MaintenanceData {
    vehicle_id: number;
    service_type: string;
    service_date: string;
    mileage: number;
    cost: number;
    notes: string;
}