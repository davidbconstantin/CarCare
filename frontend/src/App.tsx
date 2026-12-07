import { useEffect, useState, type FormEvent } from 'react';
import './App.css';

// Define what information each vehicle contains
interface Vehicle {
  id: number;
  make: string;
  model: string;
  year: number;
  current_mileage: number;
}

// Backend API address
const API = 'http://localhost:8000/vehicles';

// Default values for the vehicle form
const emptyForm = {
  make: '',
  model: '',
  year: '',
  current_mileage: ''
};

export default function App() {

  // Store vehicles and form information
  const [vehicles, setVehicles] = useState<Vehicle[]>([]);
  const [form, setForm] = useState(emptyForm);

  // Store error messages and loading states
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);
  const [loading, setLoading] = useState(true);

  // Load saved vehicles when the page opens
  useEffect(() => {
    fetch(API)
      .then(response => {
        if (!response.ok) throw new Error();
        return response.json();
      })
      .then(setVehicles)
      .catch(() => setError('Cannot connect to the backend.'))
      .finally(() => setLoading(false));
  }, []);

  // Add a new vehicle
  async function addVehicle(event: FormEvent) {

    // Prevent the page from refreshing
    event.preventDefault();

    setError('');
    setBusy(true);

    try {

      // Send vehicle information to the backend
      const response = await fetch(API, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          ...form,
          year: Number(form.year),
          current_mileage: Number(form.current_mileage)
        })
      });

      if (!response.ok) throw new Error();

      const vehicle: Vehicle = await response.json();

      // Update the vehicle list and clear the form
      setVehicles(previous => [vehicle, ...previous]);
      setForm(emptyForm);

    } catch {
      setError(
        'Could not add vehicle. Check your details and backend connection.'
      );
    } finally {
      setBusy(false);
    }
  }

  // Delete a selected vehicle
  async function deleteVehicle(id: number) {

    // Ask the user to confirm before deleting
    if (!window.confirm('Delete this vehicle?')) return;

    setError('');
    setBusy(true);

    try {

      // Send a delete request to the backend
      const response = await fetch(`${API}/${id}`, {
        method: 'DELETE'
      });

      if (!response.ok) throw new Error();

      // Remove the deleted vehicle from the displayed list
      setVehicles(previous =>
        previous.filter(vehicle => vehicle.id !== id)
      );

    } catch {
      setError('Could not delete vehicle.');
    } finally {
      setBusy(false);
    }
  }

  // Main application interface
  return <>
    {/* Application header */}
    <header>
      <strong>CarCare</strong>
      <span>V0.1</span>
    </header>

    <main>
      <h1>My Vehicles</h1>
      <p>Manage your vehicles in one place.</p>

      {/* Display the total number of saved vehicles */}
      <section className="panel">
        <p>Total vehicles</p>
        <strong className="count">
          {loading ? '…' : vehicles.length}
        </strong>
      </section>

      {/* Form for adding a new vehicle */}
      <section className="panel">
        <h2>Add a vehicle</h2>

        <form onSubmit={addVehicle}>
          <div className="fields">

            <label>
              Make
              <input
                required
                maxLength={100}
                value={form.make}
                onChange={e =>
                  setForm({...form, make: e.target.value})
                }
                placeholder="Toyota"
              />
            </label>

            <label>
              Model
              <input
                required
                maxLength={100}
                value={form.model}
                onChange={e =>
                  setForm({...form, model: e.target.value})
                }
                placeholder="Yaris"
              />
            </label>

            <label>
              Year
              <input
                required
                type="number"
                min="1900"
                max="2100"
                value={form.year}
                onChange={e =>
                  setForm({...form, year: e.target.value})
                }
                placeholder="2014"
              />
            </label>

            <label>
              Current mileage (km)
              <input
                required
                type="number"
                min="0"
                value={form.current_mileage}
                onChange={e =>
                  setForm({...form, current_mileage: e.target.value})
                }
                placeholder="125000"
              />
            </label>

          </div>

          {/* Disable the button while processing a request */}
          <button disabled={busy || loading}>
            + Add vehicle
          </button>

        </form>
      </section>

      {/* Display an error message if something goes wrong */}
      {error && <p role="alert" className="error">{error}</p>}

      {/* Display all saved vehicles */}
      <section className="panel">
        <h2>Saved vehicles</h2>

        {loading ? (
          <p>Loading...</p>
        ) : vehicles.length === 0 ? (
          <p>No vehicles to display.</p>
        ) : (
          vehicles.map(vehicle => (
            <div className="vehicle" key={vehicle.id}>

              <div>
                <strong>
                  {vehicle.make} {vehicle.model}
                </strong>

                <p>
                  {vehicle.year} · {vehicle.current_mileage.toLocaleString()} km
                </p>
              </div>

              <button
                className="delete"
                disabled={busy}
                onClick={() => deleteVehicle(vehicle.id)}
              >
                Delete
              </button>

            </div>
          ))
        )}
      </section>
    </main>
  </>;
}