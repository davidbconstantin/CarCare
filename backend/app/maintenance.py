from datetime import date, timedelta


# Recommended service intervals in kilometres and days
SERVICE_INTERVALS = {
    "oil change": (12000, 365),
    "tyre rotation": (10000, 180),
    "brake inspection": (15000, 365),
    "air filter": (20000, 365),
    "general service": (15000, 365)
}


# Calculate when the next service is due
def service_status(
    service_type,
    last_date,
    last_mileage,
    current_mileage,
    today=None
):

    if today is None:
        today = date.today()

    if current_mileage < last_mileage:
        raise ValueError(
            "Current mileage cannot be lower than service mileage"
        )

    service = service_type.strip().lower()

    # Use a default interval for unknown service types
    interval = SERVICE_INTERVALS.get(
        service,
        (15000, 365)
    )

    mileage_interval = interval[0]
    day_interval = interval[1]

    # Calculate the next service
    next_mileage = last_mileage + mileage_interval

    next_date = last_date + timedelta(
        days=day_interval
    )

    remaining_km = next_mileage - current_mileage

    remaining_days = (next_date - today).days

    # Check if the service is due or overdue
    overdue = (
        remaining_km <= 0 or remaining_days <= 0
    )

    return {
        "service_type": service_type,
        "next_service_mileage": next_mileage,
        "next_service_date": next_date.isoformat(),
        "remaining_km": remaining_km,
        "remaining_days": remaining_days,
        "overdue": overdue
    }


# Calculate total maintenance expenses
def calculate_total_cost(records):

    total = 0

    for record in records:
        total += record.cost

    return round(total, 2)


# Get the most recent record for each service type
def latest_services(records):

    services = {}

    for record in records:

        service = record.service_type.strip().lower()

        if service not in services:

            services[service] = record

        elif (
            record.service_date,
            record.id
        ) > (
            services[service].service_date,
            services[service].id
        ):

            services[service] = record

    return list(services.values())


# Generate maintenance alerts for a vehicle
def generate_alerts(records, current_mileage):

    alerts = []

    for record in latest_services(records):

        try:

            alert = service_status(
                record.service_type,
                record.service_date,
                record.mileage,
                current_mileage
            )

            alerts.append(alert)

        except ValueError as error:

            alerts.append({
                "service_type": record.service_type,
                "error": str(error)
            })

    return alerts


# Count overdue maintenance services
def count_overdue(alerts):

    total = 0

    for alert in alerts:

        if alert.get("overdue", False):
            total += 1

    return total