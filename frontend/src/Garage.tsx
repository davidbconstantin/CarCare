import { useEffect, useState, type FormEvent } from 'react';
import type { Vehicle, MaintenanceRecord } from './types';

import {
    getVehicles,
    addVehicle,
    updateVehicle,
    deleteVehicle,
    getRecords,
    addRecord,
    updateRecord,
    deleteRecord
} from './api';

import './App.css';


// Empty vehicle form
const emptyVehicle = {
    make: '',
    model: '',
    year: '',
    registration: '',
    vin: '',
    current_mileage: ''
};


// Empty maintenance form
const emptyRecord = {
    vehicle_id: '',
    service_type: '',
    service_date: '',
    mileage: '',
    cost: '',
    notes: ''
};


export default function Garage() {

    const [vehicles, setVehicles] = useState<Vehicle[]>([]);
    const [records, setRecords] = useState<MaintenanceRecord[]>([]);

    const [vehicleForm, setVehicleForm] = useState(emptyVehicle);
    const [recordForm, setRecordForm] = useState(emptyRecord);

    const [editingVehicle, setEditingVehicle] = useState<number | null>(null);
    const [editingRecord, setEditingRecord] = useState<number | null>(null);

    const [selectedVehicle, setSelectedVehicle] = useState('');

    const [error, setError] = useState('');
    const [message, setMessage] = useState('');
    const [busy, setBusy] = useState(false);
    const [loading, setLoading] = useState(true);


    // Load the data when the page opens
    useEffect(() => {
        loadData();
    }, []);


    // Get vehicles and maintenance records
    async function loadData() {

        try {
            const vehicleData = await getVehicles();
            const recordData = await getRecords();

            setVehicles(vehicleData);
            setRecords(recordData);

        } catch {
            setError('Could not load data. Check the backend connection.');
        } finally {
            setLoading(false);
        }
    }


    // Add or update a vehicle
    async function saveVehicle(event: FormEvent) {

        event.preventDefault();

        setError('');
        setMessage('');
        setBusy(true);

        const vehicle = {
            make: vehicleForm.make,
            model: vehicleForm.model,
            year: Number(vehicleForm.year),
            registration: vehicleForm.registration,
            vin: vehicleForm.vin,
            current_mileage: Number(vehicleForm.current_mileage)
        };

        try {

            if (editingVehicle === null) {

                await addVehicle(vehicle);
                setMessage('Vehicle added successfully.');

            } else {

                await updateVehicle(editingVehicle, vehicle);
                setMessage('Vehicle updated successfully.');
            }

            setVehicleForm(emptyVehicle);
            setEditingVehicle(null);

            await loadData();

        } catch {
            setError('Could not save vehicle. Check the information entered.');
        } finally {
            setBusy(false);
        }
    }


    // Fill the form with the selected vehicle
    function editVehicle(vehicle: Vehicle) {

        setError('');
        setMessage('');

        setEditingVehicle(vehicle.id);

        setVehicleForm({
            make: vehicle.make,
            model: vehicle.model,
            year: String(vehicle.year),
            registration: vehicle.registration,
            vin: vehicle.vin,
            current_mileage: String(vehicle.current_mileage)
        });
    }


    // Cancel editing a vehicle
    function cancelVehicleEdit() {

        setEditingVehicle(null);
        setVehicleForm(emptyVehicle);
    }


    // Remove a vehicle from the database
    async function removeVehicle(id: number) {

        const confirmed = window.confirm(
            'Delete this vehicle and all its maintenance records?'
        );

        if (!confirmed) {
            return;
        }

        setError('');
        setMessage('');
        setBusy(true);

        try {

            await deleteVehicle(id);

            // Reset the selected vehicle if it was deleted
            if (selectedVehicle === String(id)) {
                setSelectedVehicle('');
            }

            if (editingVehicle === id) {
                cancelVehicleEdit();
            }

            // Reset the maintenance form if it uses this vehicle
            if (recordForm.vehicle_id === String(id)) {
                cancelRecordEdit();
            }

            setMessage('Vehicle deleted successfully.');

            await loadData();

        } catch {
            setError('Could not delete vehicle.');
        } finally {
            setBusy(false);
        }
    }


    // Add or update a maintenance record
    async function saveRecord(event: FormEvent) {

        event.preventDefault();

        setError('');
        setMessage('');
        setBusy(true);

        const record = {
            vehicle_id: Number(recordForm.vehicle_id),
            service_type: recordForm.service_type,
            service_date: recordForm.service_date,
            mileage: Number(recordForm.mileage),
            cost: Number(recordForm.cost),
            notes: recordForm.notes
        };

        try {

            if (editingRecord === null) {

                await addRecord(record);
                setMessage('Maintenance record added successfully.');

            } else {

                await updateRecord(editingRecord, record);
                setMessage('Maintenance record updated successfully.');
            }

            setRecordForm(emptyRecord);
            setEditingRecord(null);

            await loadData();

        } catch {
            setError('Could not save maintenance record.');
        } finally {
            setBusy(false);
        }
    }


    // Fill the form with the selected maintenance record
    function editRecord(record: MaintenanceRecord) {

        setError('');
        setMessage('');

        setEditingRecord(record.id);

        setRecordForm({
            vehicle_id: String(record.vehicle_id),
            service_type: record.service_type,
            service_date: record.service_date,
            mileage: String(record.mileage),
            cost: String(record.cost),
            notes: record.notes
        });
    }


    // Cancel editing a maintenance record
    function cancelRecordEdit() {

        setEditingRecord(null);
        setRecordForm(emptyRecord);
    }


    // Delete a maintenance record
    async function removeRecord(id: number) {

        const confirmed = window.confirm(
            'Delete this maintenance record?'
        );

        if (!confirmed) {
            return;
        }

        setError('');
        setMessage('');
        setBusy(true);

        try {

            await deleteRecord(id);

            if (editingRecord === id) {
                cancelRecordEdit();
            }

            setMessage('Maintenance record deleted successfully.');

            await loadData();

        } catch {
            setError('Could not delete maintenance record.');
        } finally {
            setBusy(false);
        }
    }


    // Find the vehicle name using its ID
    function getVehicleName(id: number) {

        for (const vehicle of vehicles) {

            if (vehicle.id === id) {
                return vehicle.make + ' ' + vehicle.model;
            }
        }

        return 'Unknown vehicle';
    }


    // Filter the maintenance records
    let filteredRecords = records;

    if (selectedVehicle !== '') {

        filteredRecords = records.filter(
            record => record.vehicle_id === Number(selectedVehicle)
        );
    }


    // Calculate total maintenance expenses
    let totalCost = 0;

    for (const record of records) {
        totalCost = totalCost + record.cost;
    }


    return (

        <>

            <header className="header">
                <strong>CarCare</strong>
                <span>V0.3</span>
            </header>

            <main>

                <h1>My Garage</h1>

                <p className="subtitle">
                    Manage your vehicles and maintenance records.
                </p>


                {/* Display error and success messages */}

                {error && (
                    <p className="error" role="alert">
                        {error}
                    </p>
                )}

                {message && (
                    <p className="success" role="status">
                        {message}
                    </p>
                )}

                {loading && <p>Loading vehicle information...</p>}


                {/* Dashboard statistics */}

                <section className="statistics">

                    <div className="panel stat">
                        <p>Total vehicles</p>
                        <h2>{vehicles.length}</h2>
                    </div>

                    <div className="panel stat">
                        <p>Maintenance records</p>
                        <h2>{records.length}</h2>
                    </div>

                    <div className="panel stat">
                        <p>Total expenses</p>
                        <h2>€{totalCost.toFixed(2)}</h2>
                    </div>

                </section>


                {/* Vehicle form */}

                <section className="panel">

                    <h2>
                        {editingVehicle === null
                            ? 'Add a vehicle'
                            : 'Edit vehicle'}
                    </h2>

                    <form onSubmit={saveVehicle}>

                        <div className="fields">

                            <label>
                                Make

                                <input
                                    required
                                    maxLength={100}
                                    placeholder="Toyota"
                                    value={vehicleForm.make}
                                    onChange={event => setVehicleForm({
                                        ...vehicleForm,
                                        make: event.target.value
                                    })}
                                />
                            </label>

                            <label>
                                Model

                                <input
                                    required
                                    maxLength={100}
                                    placeholder="Yaris"
                                    value={vehicleForm.model}
                                    onChange={event => setVehicleForm({
                                        ...vehicleForm,
                                        model: event.target.value
                                    })}
                                />
                            </label>

                            <label>
                                Year

                                <input
                                    required
                                    type="number"
                                    min="1900"
                                    max="2100"
                                    placeholder="2014"
                                    value={vehicleForm.year}
                                    onChange={event => setVehicleForm({
                                        ...vehicleForm,
                                        year: event.target.value
                                    })}
                                />
                            </label>

                            <label>
                                Registration

                                <input
                                    required
                                    maxLength={30}
                                    placeholder="141-D-12345"
                                    value={vehicleForm.registration}
                                    onChange={event => setVehicleForm({
                                        ...vehicleForm,
                                        registration: event.target.value
                                    })}
                                />
                            </label>

                            <label>
                                VIN (optional)

                                <input
                                    maxLength={17}
                                    value={vehicleForm.vin}
                                    onChange={event => setVehicleForm({
                                        ...vehicleForm,
                                        vin: event.target.value
                                    })}
                                />
                            </label>

                            <label>
                                Current mileage (km)

                                <input
                                    required
                                    type="number"
                                    min="0"
                                    placeholder="125000"
                                    value={vehicleForm.current_mileage}
                                    onChange={event => setVehicleForm({
                                        ...vehicleForm,
                                        current_mileage: event.target.value
                                    })}
                                />
                            </label>

                        </div>

                        <div className="actions">

                            <button disabled={busy || loading}>
                                {editingVehicle === null
                                    ? 'Add vehicle'
                                    : 'Save changes'}
                            </button>

                            {editingVehicle !== null && (
                                <button
                                    type="button"
                                    className="cancel"
                                    disabled={busy}
                                    onClick={cancelVehicleEdit}
                                >
                                    Cancel
                                </button>
                            )}

                        </div>

                    </form>

                </section>


                {/* Display saved vehicles */}

                <section className="panel">

                    <h2>Saved vehicles</h2>

                    {vehicles.length === 0 && !loading && (
                        <p>No vehicles have been added.</p>
                    )}

                    {vehicles.map(vehicle => (

                        <div className="vehicle" key={vehicle.id}>

                            <div>

                                <h3>
                                    {vehicle.make} {vehicle.model}
                                </h3>

                                <span className="registration">
                                    {vehicle.registration}
                                </span>

                                <p>
                                    Year: {vehicle.year}
                                </p>

                                <p>
                                    Mileage: {vehicle.current_mileage.toLocaleString()} km
                                </p>

                                {vehicle.vin && (
                                    <p>VIN: {vehicle.vin}</p>
                                )}

                            </div>

                            <div className="actions">

                                <button
                                    className="edit"
                                    disabled={busy}
                                    onClick={() => editVehicle(vehicle)}
                                >
                                    Edit
                                </button>

                                <button
                                    className="delete"
                                    disabled={busy}
                                    onClick={() => removeVehicle(vehicle.id)}
                                >
                                    Delete
                                </button>

                            </div>

                        </div>

                    ))}

                </section>


                {/* Maintenance form */}

                <section className="panel">

                    <h2>
                        {editingRecord === null
                            ? 'Add maintenance record'
                            : 'Edit maintenance record'}
                    </h2>

                    {vehicles.length === 0 && (
                        <p>Add a vehicle before adding maintenance records.</p>
                    )}

                    <form onSubmit={saveRecord}>

                        <div className="fields">

                            <label>
                                Vehicle

                                <select
                                    required
                                    value={recordForm.vehicle_id}
                                    onChange={event => setRecordForm({
                                        ...recordForm,
                                        vehicle_id: event.target.value
                                    })}
                                >

                                    <option value="">
                                        Select a vehicle
                                    </option>

                                    {vehicles.map(vehicle => (

                                        <option
                                            key={vehicle.id}
                                            value={vehicle.id}
                                        >
                                            {vehicle.make} {vehicle.model}
                                            {' - '}
                                            {vehicle.registration}
                                        </option>

                                    ))}

                                </select>
                            </label>

                            <label>
                                Service type

                                <input
                                    required
                                    maxLength={100}
                                    placeholder="Oil Change"
                                    value={recordForm.service_type}
                                    onChange={event => setRecordForm({
                                        ...recordForm,
                                        service_type: event.target.value
                                    })}
                                />
                            </label>

                            <label>
                                Service date

                                <input
                                    required
                                    type="date"
                                    value={recordForm.service_date}
                                    onChange={event => setRecordForm({
                                        ...recordForm,
                                        service_date: event.target.value
                                    })}
                                />
                            </label>

                            <label>
                                Mileage (km)

                                <input
                                    required
                                    type="number"
                                    min="0"
                                    value={recordForm.mileage}
                                    onChange={event => setRecordForm({
                                        ...recordForm,
                                        mileage: event.target.value
                                    })}
                                />
                            </label>

                            <label>
                                Cost (€)

                                <input
                                    required
                                    type="number"
                                    min="0"
                                    step="0.01"
                                    value={recordForm.cost}
                                    onChange={event => setRecordForm({
                                        ...recordForm,
                                        cost: event.target.value
                                    })}
                                />
                            </label>

                            <label>
                                Notes

                                <textarea
                                    maxLength={1000}
                                    placeholder="Enter maintenance details"
                                    value={recordForm.notes}
                                    onChange={event => setRecordForm({
                                        ...recordForm,
                                        notes: event.target.value
                                    })}
                                />
                            </label>

                        </div>

                        <div className="actions">

                            <button
                                disabled={
                                    busy ||
                                    loading ||
                                    vehicles.length === 0
                                }
                            >
                                {editingRecord === null
                                    ? 'Add record'
                                    : 'Save changes'}
                            </button>

                            {editingRecord !== null && (
                                <button
                                    type="button"
                                    className="cancel"
                                    disabled={busy}
                                    onClick={cancelRecordEdit}
                                >
                                    Cancel
                                </button>
                            )}

                        </div>

                    </form>

                </section>


                {/* Display maintenance records */}

                <section className="panel">

                    <h2>Maintenance history</h2>

                    <label className="filter">
                        Filter by vehicle

                        <select
                            value={selectedVehicle}
                            onChange={event =>
                                setSelectedVehicle(event.target.value)
                            }
                        >

                            <option value="">
                                All vehicles
                            </option>

                            {vehicles.map(vehicle => (

                                <option
                                    key={vehicle.id}
                                    value={vehicle.id}
                                >
                                    {vehicle.make} {vehicle.model}
                                    {' - '}
                                    {vehicle.registration}
                                </option>

                            ))}

                        </select>

                    </label>

                    {filteredRecords.length === 0 && !loading && (
                        <p>No maintenance records found.</p>
                    )}

                    {filteredRecords.map(record => (

                        <div className="record" key={record.id}>

                            <div>

                                <h3>{record.service_type}</h3>

                                <p>
                                    Vehicle: {getVehicleName(record.vehicle_id)}
                                </p>

                                <p>
                                    Date: {record.service_date}
                                </p>

                                <p>
                                    Mileage: {record.mileage.toLocaleString()} km
                                </p>

                                <p className="cost">
                                    €{record.cost.toFixed(2)}
                                </p>

                                {record.notes && (
                                    <p className="notes">
                                        {record.notes}
                                    </p>
                                )}

                            </div>

                            <div className="actions">

                                <button
                                    className="edit"
                                    disabled={busy}
                                    onClick={() => editRecord(record)}
                                >
                                    Edit
                                </button>

                                <button
                                    className="delete"
                                    disabled={busy}
                                    onClick={() => removeRecord(record.id)}
                                >
                                    Delete
                                </button>

                            </div>

                        </div>

                    ))}

                </section>

                <footer>
                    CarCare V0.3 - Vehicle Maintenance Tracker
                </footer>

            </main>

        </>

    );
}