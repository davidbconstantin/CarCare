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

export interface User {
    id: number;
    email: string;
}

export interface LoginData {
    email: string;
    password: string;
}

export interface TokenResponse {
    access_token: string;
    token_type: string;
}

// Maintenance prediction returned by the backend
export interface MaintenanceAlert {
    service_type: string;
    next_service_mileage?: number;
    next_service_date?: string;
    remaining_km?: number;
    remaining_days?: number;
    overdue?: boolean;
    error?: string;
}

// Maintenance information for an individual vehicle
export interface VehicleInsights {
    vehicle_id: number;
    vehicle: string;
    current_mileage: number;
    total_records: number;
    total_cost: number;
    overdue_services: number;
    maintenance_alerts: MaintenanceAlert[];
}