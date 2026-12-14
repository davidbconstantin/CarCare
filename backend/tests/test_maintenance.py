from datetime import date
from types import SimpleNamespace

import pytest

from app.maintenance import (
    service_status,
    calculate_total_cost,
    latest_services,
    count_overdue
)


# Test normal service prediction
def test_service_prediction():

    result = service_status(
        "Oil Change",
        date(2026, 12, 1),
        120000,
        125000,
        today=date(2026, 12, 14)
    )

    assert result["next_service_mileage"] == 132000
    assert result["remaining_km"] == 7000
    assert result["next_service_date"] == "2027-12-01"
    assert result["overdue"] is False


# Test overdue service by mileage
def test_overdue_mileage():

    result = service_status(
        "Oil Change",
        date(2026, 12, 1),
        120000,
        135000,
        today=date(2026, 12, 14)
    )

    assert result["overdue"] is True


# Test overdue service by date
def test_overdue_date():

    result = service_status(
        "Oil Change",
        date(2025, 1, 1),
        120000,
        125000,
        today=date(2026, 12, 14)
    )

    assert result["overdue"] is True


# Test invalid mileage
def test_invalid_mileage():

    with pytest.raises(ValueError):

        service_status(
            "Oil Change",
            date(2026, 12, 1),
            120000,
            110000
        )


# Test default service interval
def test_default_interval():

    result = service_status(
        "Other Service",
        date(2026, 12, 1),
        100000,
        105000,
        today=date(2026, 12, 14)
    )

    assert result["next_service_mileage"] == 115000


# Test total maintenance expenses
def test_total_cost():

    records = [
        SimpleNamespace(cost=85),
        SimpleNamespace(cost=150),
        SimpleNamespace(cost=200)
    ]

    assert calculate_total_cost(records) == 435


# Test selection of the latest service
def test_latest_service():

    records = [
        SimpleNamespace(
            id=1,
            service_type="Oil Change",
            service_date=date(2025, 12, 1)
        ),
        SimpleNamespace(
            id=2,
            service_type="Oil Change",
            service_date=date(2026, 12, 1)
        )
    ]

    result = latest_services(records)

    assert len(result) == 1
    assert result[0].id == 2


# Test overdue service count
def test_overdue_count():

    alerts = [
        {"overdue": True},
        {"overdue": False},
        {"overdue": True}
    ]

    assert count_overdue(alerts) == 2


# Test a vehicle without maintenance records
def test_empty_records():

    assert calculate_total_cost([]) == 0
    assert latest_services([]) == []
    assert count_overdue([]) == 0