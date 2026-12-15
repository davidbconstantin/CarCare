import { useEffect, useState } from 'react';
import { Wallet, Receipt, TrendingUp } from 'lucide-react';

import { getVehicles, getRecords } from '../api';
import type { Vehicle, MaintenanceRecord } from '../types';

import StatCard from '../components/StatCard';
import ExpenseChart from '../components/ExpenseChart';

export default function Expenses() {

    const [vehicles, setVehicles] = useState<Vehicle[]>([]);
    const [records, setRecords] = useState<MaintenanceRecord[]>([]);
    const [selectedVehicle, setSelectedVehicle] = useState('');
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        loadExpenses();
    }, []);

    // Load vehicles and maintenance records
    async function loadExpenses() {
        try {
            setVehicles(await getVehicles());
            setRecords(await getRecords());
        } catch {
            setError('Unable to load expenses.');
        } finally {
            setLoading(false);
        }
    }

    // Filter records by vehicle
    const filteredRecords = selectedVehicle
        ? records.filter(
            record => record.vehicle_id === Number(selectedVehicle)
        )
        : records;

    // Calculate total expenses
    let totalExpenses = 0;

    for (const record of filteredRecords) {
        totalExpenses += record.cost;
    }

    const averageCost = filteredRecords.length > 0
        ? totalExpenses / filteredRecords.length
        : 0;

    function getVehicleName(id: number) {

        const vehicle = vehicles.find(
            vehicle => vehicle.id === id
        );

        return vehicle
            ? `${vehicle.make} ${vehicle.model}`
            : 'Unknown vehicle';
    }

    if (loading) {
        return <p>Loading expenses...</p>;
    }

    if (error) {
        return <div className="alert alert-danger">{error}</div>;
    }

    return (
        <div>

            <div className="dashboard-heading">
                <h1>Maintenance Expenses</h1>
                <p>Track and analyse your vehicle spending.</p>
            </div>

            <div className="dashboard-panel">

                <label htmlFor="expense-vehicle" className="form-label">
                    Select Vehicle
                </label>

                <select
                    id="expense-vehicle"
                    className="form-select"
                    value={selectedVehicle}
                    onChange={event =>
                        setSelectedVehicle(event.target.value)
                    }
                >
                    <option value="">All Vehicles</option>

                    {vehicles.map(vehicle => (
                        <option key={vehicle.id} value={vehicle.id}>
                            {vehicle.make} {vehicle.model}
                        </option>
                    ))}

                </select>

            </div>

            <div className="row g-3 mb-4">

                <div className="col-md-4">
                    <StatCard
                        title="Total Expenses"
                        value={`€${totalExpenses.toFixed(2)}`}
                        icon={<Wallet />}
                    />
                </div>

                <div className="col-md-4">
                    <StatCard
                        title="Transactions"
                        value={filteredRecords.length}
                        icon={<Receipt />}
                    />
                </div>

                <div className="col-md-4">
                    <StatCard
                        title="Average Cost"
                        value={`€${averageCost.toFixed(2)}`}
                        icon={<TrendingUp />}
                    />
                </div>

            </div>

            <ExpenseChart records={filteredRecords} />

            <div className="dashboard-panel">

                <h3>Expense History</h3>

                {filteredRecords.length === 0 ? (

                    <p>No expenses recorded.</p>

                ) : (

                    <div className="table-responsive">

                        <table className="table">

                            <thead>
                                <tr>
                                    <th>Vehicle</th>
                                    <th>Service</th>
                                    <th>Date</th>
                                    <th>Cost</th>
                                </tr>
                            </thead>

                            <tbody>

                                {filteredRecords.map(record => (
                                    <tr key={record.id}>
                                        <td>
                                            {getVehicleName(record.vehicle_id)}
                                        </td>
                                        <td>{record.service_type}</td>
                                        <td>{record.service_date}</td>
                                        <td>€{record.cost.toFixed(2)}</td>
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