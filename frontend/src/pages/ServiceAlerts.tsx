import { useEffect, useState } from 'react';
import { AlertTriangle, CheckCircle, Wrench } from 'lucide-react';

import { getVehicles, getVehicleInsights } from '../api';
import type { VehicleInsights } from '../types';

export default function ServiceAlerts() {

    const [insights, setInsights] = useState<VehicleInsights[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');

    useEffect(() => {
        loadAlerts();
    }, []);

    // Retrieve maintenance predictions for all vehicles
    async function loadAlerts() {

        try {

            const vehicles = await getVehicles();
            const results: VehicleInsights[] = [];

            for (const vehicle of vehicles) {

                const result = await getVehicleInsights(vehicle.id);

                results.push(result);
            }

            setInsights(results);

        } catch {

            setError('Unable to load service alerts.');

        } finally {

            setLoading(false);
        }
    }

    if (loading) {
        return <p>Loading service alerts...</p>;
    }

    if (error) {
        return <div className="alert alert-danger">{error}</div>;
    }

    return (
        <div>

            <div className="dashboard-heading">
                <h1>Service Alerts</h1>
                <p>Keep track of upcoming and overdue maintenance.</p>
            </div>

            <div className="alert alert-info">
                Service predictions are estimates based on general
                maintenance intervals. Always check your vehicle
                manufacturer's recommendations.
            </div>

            {insights.length === 0 && (
                <div className="dashboard-panel">
                    <p>Add a vehicle to view service predictions.</p>
                </div>
            )}

            {insights.map(vehicle => (

                <div
                    className="dashboard-panel"
                    key={vehicle.vehicle_id}
                >

                    <h3>{vehicle.vehicle}</h3>

                    <p>
                        Current mileage:
                        {' '}
                        {vehicle.current_mileage.toLocaleString()} km
                    </p>

                    {vehicle.maintenance_alerts.length === 0 && (
                        <p>No maintenance history available.</p>
                    )}

                    {vehicle.maintenance_alerts.map((alert, index) => (

                        <div
                            key={index}
                            className={
                                alert.error
                                    ? 'service-alert alert-warning'
                                    : alert.overdue
                                        ? 'service-alert service-overdue'
                                        : 'service-alert service-upcoming'
                            }
                        >

                            <div className="service-alert-heading">

                                {alert.error || alert.overdue ? (
                                    <AlertTriangle size={22} />
                                ) : (
                                    <CheckCircle size={22} />
                                )}

                                <h4>{alert.service_type}</h4>

                                <span>
                                    {alert.error
                                        ? 'Unavailable'
                                        : alert.overdue
                                            ? 'Overdue / Due'
                                            : 'Upcoming'}
                                </span>

                            </div>

                            {alert.error ? (

                                <p>{alert.error}</p>

                            ) : (

                                <div className="row g-3">

                                    <div className="col-md-3">
                                        <small>Next service date</small>
                                        <strong>
                                            {alert.next_service_date}
                                        </strong>
                                    </div>

                                    <div className="col-md-3">
                                        <small>Next service mileage</small>
                                        <strong>
                                            {alert.next_service_mileage?.toLocaleString()} km
                                        </strong>
                                    </div>

                                    <div className="col-md-3">
                                        <small>Remaining distance</small>
                                        <strong>
                                            {alert.remaining_km} km
                                        </strong>
                                    </div>

                                    <div className="col-md-3">
                                        <small>Remaining days</small>
                                        <strong>
                                            {alert.remaining_days}
                                        </strong>
                                    </div>

                                </div>

                            )}

                        </div>

                    ))}

                </div>

            ))}

            <p className="text-muted">
                <Wrench size={16} /> Predictions are calculated
                from your recorded maintenance history.
            </p>

        </div>
    );
}