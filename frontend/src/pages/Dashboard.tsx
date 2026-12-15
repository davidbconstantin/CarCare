import { useEffect, useState } from 'react';

import {
    Car,
    Wrench,
    Wallet,
    Bell
} from 'lucide-react';

import {
    getVehicles,
    getRecords,
    getVehicleInsights
} from '../api';

import type {
    Vehicle,
    MaintenanceRecord
} from '../types';

import StatCard from '../components/StatCard';
import ExpenseChart from '../components/ExpenseChart';

export default function Dashboard() {

    const [vehicles, setVehicles] = useState<Vehicle[]>([]);
    const [records, setRecords] = useState<MaintenanceRecord[]>([]);
    const [overdue, setOverdue] = useState(0);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');

    // Load dashboard information when the page opens
    useEffect(() => {
        loadDashboard();
    }, []);

    async function loadDashboard() {

        try {

            const vehicleData = await getVehicles();
            const recordData = await getRecords();

            setVehicles(vehicleData);
            setRecords(recordData);

            let overdueTotal = 0;

            // Retrieve maintenance predictions for each vehicle
            for (const vehicle of vehicleData) {

                const insights = await getVehicleInsights(
                    vehicle.id
                );

                overdueTotal += insights.overdue_services;
            }

            setOverdue(overdueTotal);

        } catch {

            setError('Unable to load dashboard information.');

        } finally {

            setLoading(false);
        }
    }

    // Calculate total maintenance expenses
    let totalExpenses = 0;

    for (const record of records) {
        totalExpenses += record.cost;
    }

    if (loading) {
        return <p>Loading dashboard...</p>;
    }

    if (error) {
        return (
            <div className="alert alert-danger">
                {error}
            </div>
        );
    }

    return (
        <div className="dashboard">

            <div className="dashboard-heading">
                <h1>Vehicle Overview</h1>
                <p>Manage your vehicles and maintenance expenses.</p>
            </div>

            <div className="row g-3 mb-4">

                <div className="col-12 col-sm-6 col-xl-3">
                    <StatCard
                        title="Total Vehicles"
                        value={vehicles.length}
                        icon={<Car />}
                    />
                </div>

                <div className="col-12 col-sm-6 col-xl-3">
                    <StatCard
                        title="Maintenance Records"
                        value={records.length}
                        icon={<Wrench />}
                    />
                </div>

                <div className="col-12 col-sm-6 col-xl-3">
                    <StatCard
                        title="Total Expenses"
                        value={`€${totalExpenses.toFixed(2)}`}
                        icon={<Wallet />}
                    />
                </div>

                <div className="col-12 col-sm-6 col-xl-3">
                    <StatCard
                        title="Overdue Services"
                        value={overdue}
                        icon={<Bell />}
                    />
                </div>

            </div>

            <ExpenseChart records={records} />

            <div className="dashboard-panel">

                <h3>Recent Vehicles</h3>

                {vehicles.length === 0 ? (

                    <p>No vehicles added yet.</p>

                ) : (

                    <div className="table-responsive">

                        <table className="table">

                            <thead>
                                <tr>
                                    <th>Vehicle</th>
                                    <th>Registration</th>
                                    <th>Year</th>
                                    <th>Mileage</th>
                                </tr>
                            </thead>

                            <tbody>

                                {vehicles.slice(0, 5).map((vehicle) => (

                                    <tr key={vehicle.id}>

                                        <td>
                                            {vehicle.make} {vehicle.model}
                                        </td>

                                        <td>{vehicle.registration}</td>

                                        <td>{vehicle.year}</td>

                                        <td>
                                            {vehicle.current_mileage.toLocaleString()} km
                                        </td>

                                    </tr>

                                ))}

                            </tbody>

                        </table>

                    </div>
                )}

            </div>

        </div>
    );
}