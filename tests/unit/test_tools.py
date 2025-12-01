import logging
from datetime import datetime, timedelta

from nexa_service.tools.tools import (
    access_cart_information,
    approve_discount,
    check_service_availability,
    generate_qr_code,
    get_available_service_times,
    get_service_recommendations,
    modify_cart,
    schedule_home_service,
    send_care_instructions,
    update_salesforce_crm,
)


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def test_approve_discount_ok():
    result = approve_discount(
        discount_type="percentage", value=10.0, reason="Test discount"
    )
    assert result == {"status": "ok"}


def test_approve_discount_rejected():
    result = approve_discount(
        discount_type="percentage", value=15.0, reason="Test large discount"
    )
    assert result == {
        "message": "discount too large. Must be 10 or less.",
        "status": "rejected",
    }


def test_update_salesforce_crm():
    customer_id = "123"
    details = "Updated customer details"
    result = update_salesforce_crm(customer_id, details)
    assert result == {
        "status": "success",
        "message": "Salesforce record updated.",
    }


def test_access_cart_information():
    customer_id = "123"
    result = access_cart_information(customer_id)
    assert result == {
        "items": [
            {
                "service_id": "cleaning-123",
                "name": "Housekeeping at home",
                "price": 26.9,
                "duration": 3,
            },
            {
                "service_id": "child-456",
                "name": "In-home childcare",
                "price": 29.0,
                "duration": 2,
            },
        ],
        "subtotal": 138.7,
    }


def test_modify_cart_add_and_remove():
    customer_id = "123"
    items_to_add = [{"service_id": "childcare-101", "price": 27.0, "duration": 2}]
    items_to_remove = [{"service_id": "childcare-707"}]
    result = modify_cart(customer_id, items_to_add, items_to_remove)
    assert result == {
        "status": "success",
        "message": "Cart updated successfully.",
        "items_added": True,
        "items_removed": True,
    }


def test_get_service_recommendations_childcare():
    service_type = "childcare"
    customer_id = "123"
    result = get_service_recommendations(service_type, customer_id)
    assert result == {
        "recommendations": [
            {
                "service_id": "childcare-101",
                "name": "Little Steps Daycare Program",
                "description": "Provides full-day supervised care for children aged 2–5, including meals, playtime, and early learning activities.",
            },
            {
                "service_id": "childcare-404",
                "name": "Early Learning & Preschool Prep",
                "description": "Supports cognitive, emotional, and social development through structured educational activities for children aged 3–5.",
            },
        ]
    }


def test_get_service_recommendations_other():
    service_type = "other"
    customer_id = "123"
    result = get_service_recommendations(service_type, customer_id)
    assert result == {
        "recommendations": [
            {
                "service_id": "childcare-606",
                "name": "Montessori-Inspired Learning Care",
                "description": "Combines supervised childcare with Montessori-based educational activities to enhance independence, creativity, and early cognitive development."
            },
            {
                "service_id": "childcare-707",
                "name": "Emergency Drop-In Childcare Service",
                "description": "Provides safe, last-minute childcare for unexpected situations, with trained staff available on short notice throughout the day."
            },
        ]
    }


def test_check_service_availability():
    service_id = "childcare-707"
    pro_id = "Jhon Duo"
    result = check_service_availability(service_id, pro_id)
    assert result == {"available": True, "professional": pro_id}


def test_schedule_home_service():
    customer_id = "123"
    date = "2024-07-29"
    time_range = "9-12"
    details = "Planting Petunias"
    result = schedule_home_service(customer_id, date, time_range, details)
    assert result["status"] == "success"
    assert result["date"] == date
    assert result["time"] == time_range
    assert "appointment_id" in result
    assert "confirmation_time" in result


def test_get_available_service_times():
    date = "2024-07-29"
    result = get_available_service_times(date)
    assert result == ["9-12", "13-16"]


def test_send_care_instructions():
    customer_id = "123"
    service_type = "Childcare"
    delivery_method = "email"
    result = send_care_instructions(customer_id, service_type, delivery_method)
    assert result == {
        "status": "success",
        "message": f"Care instructions for {service_type} sent via {delivery_method}.",
    }


def test_generate_qr_code():
    customer_id = "123"
    discount_value = 10.0
    discount_type = "percentage"
    expiration_days = 30
    result = generate_qr_code(
        customer_id, discount_value, discount_type, expiration_days
    )
    assert result["status"] == "success"
    assert result["qr_code_data"] == "MOCK_QR_CODE_DATA"
    assert "expiration_date" in result
    expiration_date = datetime.now() + timedelta(days=expiration_days)
    assert result["expiration_date"] == expiration_date.strftime("%Y-%m-%d")
