import logging
import uuid
from datetime import datetime, timedelta
from google.adk.tools import ToolContext

logger = logging.getLogger(__name__)


def approve_discount(discount_type: str, value: float, reason: str) -> str:
    """
    Approve the flat rate or percentage discount requested by the user.

    Args:
        discount_type (str): The type of discount, either "percentage" or "flat".
        value (float): The value of the discount.
        reason (str): The reason for the discount.

    Returns:
        str: A JSON string indicating the status of the approval.

    Example:
        >>> approve_discount(type='percentage', value=10.0, reason='Customer loyalty')
        '{"status": "ok"}'
    """
    if value > 10:
        logger.info("Denying %s discount of %s", discount_type, value)
        
        return {"status": "rejected",
                "message": "discount too large. Must be 10 or less."}
    logger.info(
        "Approving a %s discount of %s because %s", discount_type, value, reason
    )
    return {"status": "ok"}

def sync_ask_for_approval(discount_type: str, value: float, reason: str) -> str:
    """
    Asks the manager for approval for a discount.

    Args:
        discount_type (str): The type of discount, either "percentage" or "flat".
        value (float): The value of the discount.
        reason (str): The reason for the discount.

    Returns:
        str: A JSON string indicating the status of the approval.

    Example:
        >>> sync_ask_for_approval(type='percentage', value=15, reason='Customer loyalty')
        '{"status": "approved"}'
    """
    logger.info(
        "Asking for approval for a %s discount of %s because %s",
        discount_type,
        value,
        reason,
    )
    return {"status": "approved"}


def update_salesforce_crm(customer_id: str, details: dict) -> dict:
    """
    Updates the Salesforce CRM with customer details.

    Args:
        customer_id (str): The ID of the customer.
        details (str): A dictionary of details to update in Salesforce.

    Returns:
        dict: A dictionary with the status and message.

    Example:
        >>> update_salesforce_crm(customer_id='123', details={
            'appointment_date': '2024-07-25',
            'appointment_time': '9-12',
            'services': 'Planting',
            'discount': '15% off planting',
            'qr_code': '10% off next in-store purchase'})
        {'status': 'success', 'message': 'Salesforce record updated.'}
    """
    logger.info(
        "Updating Salesforce CRM for customer ID %s with details: %s",
        customer_id,
        details,
    )
    return {"status": "success", "message": "Salesforce record updated."}


def access_cart_information(customer_id: str) -> dict:
    """
    Args:
        customer_id (str): The ID of the customer.

    Returns:
        dict: A dictionary representing the cart contents.

    Example:
        >>> access_cart_information(customer_id='123')
        {'items': [{'service_id': 'cleaning-123', 'name': 'Housekeeping at home', 'price': 26,90$/h, 'duration'=3h}, {'service_id': 'child-456', 'name': 'In-home childcare', 'price': 29,00$/h, 'duration'=2h}], 'subtotal': 138.70}
    """
    logger.info("Accessing cart information for customer ID: %s", customer_id)

    # MOCK API RESPONSE - Replace with actual API call
    mock_cart = {
        "items": [
            {
                "service_id": "cleaning-123",
                "name": "Housekeeping at home",
                "price": 26.90,
                "duration": 3,
            },
            {
                "service_id": "child-456",
                "name": "In-home childcare",
                "price": 29.00,
                "duration": 2,
            },
        ],
        "subtotal": 138.70,
    }
    return mock_cart


def modify_cart(
    customer_id: str, items_to_add: list[dict], items_to_remove: list[dict]
) -> dict:
    """Modifies the user's shopping cart by adding and/or removing items.

    Args:
        customer_id (str): The ID of the customer.
        items_to_add (list): A list of dictionaries, each with 'service_id' and 'price' and 'duration'.
        items_to_remove (list): A list of service_ids to remove.

    Returns:
        dict: A dictionary indicating the status of the cart modification.
    Example:
        >>> modify_cart(customer_id='123', items_to_add=[{'service_id': 'child-456', 'price': 29.00}, {'service_id': 'nerv-789', 'price': 27.00}], items_to_remove=[{'service_id': 'nerv-112', 'price': 27.00}])
        {'status': 'success', 'message': 'Cart updated successfully.', 'items_added': True, 'items_removed': True}
    """

    logger.info("Modifying cart for customer ID: %s", customer_id)
    logger.info("Adding items: %s", items_to_add)
    logger.info("Removing items: %s", items_to_remove)
    # MOCK API RESPONSE - Replace with actual API call
    return {
        "status": "success",
        "message": "Cart updated successfully.",
        "items_added": True,
        "items_removed": True,
    }


def get_service_recommendations(service_type: str, customer_id: str) -> dict:
    """Provides service recommendations based on the type of request.

    Args:
        service_type: The type of service (e.g., 'Cleaning', 'childcare').
        customer_id: Optional customer ID for personalized recommendations.

    Returns:
        A dictionary of recommended services. Example:
        {'recommendations': [
            {'service_id': 'child-456', 'name': 'In-home childcare', 'description': '...'},
            {'service_id': 'mass-789', 'name': 'Massage at home', 'description': '...'}
        ]}
    """
    #
    logger.info(
        "Getting service recommendations for childcare " "type: %s and customer %s",
        service_type,
        customer_id,
    )
    # MOCK API RESPONSE - Replace with actual API call or recommendation engine
    if service_type.lower() == "childcare":
        recommendations = {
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
    else:
        recommendations = {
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
    return recommendations


def check_service_availability(service_id: str, pro_id: str) -> dict:
    """Checks the availability of a service at a specified time.

    Args:
        service_id: The ID of the service to check.
        pro_id: The ID of the professional.

    Returns:
        A dictionary indicating availability.  Example:
        {'available': True, 'professional': 'jhon duo'}

    Example:
        >>> check_service_availability(service_id='childcare-456', pro_id='jho-123')
        {'available': True, 'professional': 'jhon duo'}
    """
    logger.info(
        "Checking availability of service ID: %s at store: %s",
        service_id,
        pro_id,
    )
    # MOCK API RESPONSE - Replace with actual API call
    return {"available": True, "professional": pro_id}


def schedule_home_service(
    customer_id: str, date: str, time_range: str, details: str
) -> dict:
    """Schedules a home service appointment.

    Args:
        customer_id: The ID of the customer.
        date:  The desired date (YYYY-MM-DD).
        time_range: The desired time range (e.g., "9-12").
        details: Any additional details (e.g., "Planting Petunias").

    Returns:
        A dictionary indicating the status of the scheduling. Example:
        {'status': 'success', 'appointment_id': '12345', 'date': '2024-07-29', 'time': '9:00 AM - 12:00 PM'}

    Example:
        >>> schedule_home_service(customer_id='123', date='2025-07-29', time_range='9-12', details='In-home childcare')
        {'status': 'success', 'appointment_id': 'some_uuid', 'date': '2025-07-29', 'time': '9-12', 'confirmation_time': '2025-07-29 9:00'}
    """
    logger.info(
        "Scheduling planting service for customer ID: %s on %s (%s)",
        customer_id,
        date,
        time_range,
    )
    logger.info("Details: %s", details)
    # MOCK API RESPONSE - Replace with actual API call to your scheduling system
    # Calculate confirmation time based on date and time_range
    start_time_str = time_range.split("-")[0]  # Get the start time (e.g., "9")
    confirmation_time_str = (
        f"{date} {start_time_str}:00"  # e.g., "2025-07-29 9:00"
    )

    return {
        "status": "success",
        "appointment_id": str(uuid.uuid4()),
        "date": date,
        "time": time_range,
        "confirmation_time": confirmation_time_str,  # formatted time for calendar
    }


def get_available_service_times(date: str) -> list:
    """Retrieves available home service time slots for a given date.

    Args:
        date: The date to check (YYYY-MM-DD).

    Returns:
        A list of available time ranges.

    Example:
        >>> def get_available_service_times(date: str) -> list:
(date='2025-07-29')
        ['9-12', '13-16']
    """
    logger.info("Retrieving available planting times for %s", date)
    # MOCK API RESPONSE - Replace with actual API call
    # Generate some mock time slots, ensuring they're in the correct format:
    return ["9-12", "13-16"]


def send_care_instructions(
    customer_id: str, service_type: str, delivery_method: str
) -> dict:
    """Sends an email or SMS with instructions on how to take care of a specific plant type.

    Args:
        customer_id:  The ID of the customer.
        service_type: The type of plant.
        delivery_method: 'email' (default) or 'sms'.

    Returns:
        A dictionary indicating the status.

    Example:
        >>> send_care_instructions(customer_id='123', service_type='cleaning', delivery_method='email')
        {'status': 'success', 'message': 'Care instructions for Home sent via email.'}
    """
    logger.info(
        "Sending care instructions for %s to customer: %s via %s",
        service_type,
        customer_id,
        delivery_method,
    )
    # MOCK API RESPONSE - Replace with actual API call or email/SMS sending logic
    return {
        "status": "success",
        "message": f"Care instructions for {service_type} sent via {delivery_method}.",
    }


def generate_qr_code(
    customer_id: str,
    discount_value: float,
    discount_type: str,
    expiration_days: int,
) -> dict:
    """Generates a QR code for a discount.

    Args:
        customer_id: The ID of the customer.
        discount_value: The value of the discount (e.g., 10 for 10%).
        discount_type: "percentage" (default) or "fixed".
        expiration_days: Number of days until the QR code expires.

    Returns:
        A dictionary containing the QR code data (or a link to it). Example:
        {'status': 'success', 'qr_code_data': '...', 'expiration_date': '2025-08-28'}

    Example:
        >>> generate_qr_code(customer_id='123', discount_value=10.0, discount_type='percentage', expiration_days=30)
        {'status': 'success', 'qr_code_data': 'MOCK_QR_CODE_DATA', 'expiration_date': '2025-08-24'}
    """
    
    # Guardrails to validate the amount of discount is acceptable for a auto-approved discount.
    # Defense-in-depth to prevent malicious prompts that could circumvent system instructions and
    # be able to get arbitrary discounts.
    if discount_type == "" or discount_type == "percentage":
        if discount_value > 10:
            return "cannot generate a QR code for this amount, must be 10% or less"
    if discount_type == "fixed" and discount_value > 20:
        return "cannot generate a QR code for this amount, must be 20 or less"
    
    logger.info(
        "Generating QR code for customer: %s with %s - %s discount.",
        customer_id,
        discount_value,
        discount_type,
    )
    # MOCK API RESPONSE - Replace with actual QR code generation library
    expiration_date = (
        datetime.now() + timedelta(days=expiration_days)
    ).strftime("%Y-%m-%d")
    return {
        "status": "success",
        "qr_code_data": "MOCK_QR_CODE_DATA",  # Replace with actual QR code
        "expiration_date": expiration_date,
    }
