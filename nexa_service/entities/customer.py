from typing import List, Dict, Optional
from pydantic import BaseModel, Field, ConfigDict


class Address(BaseModel):
    """
    Represents a customer's address.
    """

    street: str
    city: str
    state: str
    zip: str
    model_config = ConfigDict(from_attributes=True)


class Service(BaseModel):
    """
    Represents a service in a customer's purchase history.
    """

    service_id: str
    name: str
    price: float
    model_config = ConfigDict(from_attributes=True)


class Purchase(BaseModel):
    """
    Represents a customer's purchase.
    """

    date: str
    items: List[Service]
    total_amount: float
    model_config = ConfigDict(from_attributes=True)


class CommunicationPreferences(BaseModel):
    """
    Represents a customer's communication preferences.
    """

    email: bool = True
    sms: bool = True
    push_notifications: bool = True
    model_config = ConfigDict(from_attributes=True)


class HomeProfile(BaseModel):
    """
    Represents a customer's home profile.
    """

    type: str
    surface: int
    location: str
    classification: str
    interests: List[str]
    model_config = ConfigDict(from_attributes=True)


class Customer(BaseModel):
    """
    Represents a customer.
    """

    account_number: str
    customer_id: str
    customer_first_name: str
    customer_last_name: str
    email: str
    phone_number: str
    customer_start_date: str
    years_as_customer: int
    billing_address: Address
    purchase_history: List[Purchase]
    loyalty_points: int
    preferred_professional: str
    communication_preferences: CommunicationPreferences
    home_profile: HomeProfile
    scheduled_appointments: Dict = Field(default_factory=dict)
    model_config = ConfigDict(from_attributes=True)

    def to_json(self) -> str:
        """
        Converts the Customer object to a JSON string.

        Returns:
            A JSON string representing the Customer object.
        """
        return self.model_dump_json(indent=4)

    @staticmethod
    def get_customer(current_customer_id: str) -> Optional["Customer"]:
        """
        Retrieves a customer based on their ID.

        Args:
            customer_id: The ID of the customer to retrieve.

        Returns:
            The Customer object if found, None otherwise.
        """
        # In a real application, this would involve a database lookup.
        # For this example, we'll just return a dummy customer.
        return Customer(
            customer_id=current_customer_id,
            account_number="428765091",
            customer_first_name="Satoshi",
            customer_last_name="Nakamoto",
            email="Satoshi.Nakamoto@example.com",
            phone_number="+1-702-555-1212",
            customer_start_date="2023-06-10",
            years_as_customer=3,
            billing_address=Address(
                street="123 Main St", city="Anytown", state="CA", zip="12345"
            ),
            purchase_history=[  # Example purchase history
                Purchase(
                    date="2024-03-05",
                    items=[
                        Service(
                            service_id="childcare-606",
                            name="Montessori-Inspired Learning Care",
                            price=23.00,
                            duration=2,
                        ),
                        Service(
                            service_id="cleaning-808",
                            name="Standard Home Cleaning",
                            price=25.00,
                            duration=3,
                        ),
                    ],
                    total_amount=121.00,
                ),
                Purchase(
                    date="2024-07-12",
                    items=[
                        Service(
                            service_id="childcare-707",
                            name="Emergency Drop-In Childcare Service",
                            price=26.50,
                            duration=1,
                        ),
                        Service(
                            service_id="cleaning-909",
                            name="Deep Cleaning & Sanitation",
                            price=23.00,
                            duration=3,
                        ),
                    ],
                    total_amount=95.5,
                ),
                Purchase(
                    date="2024-01-20",
                    items=[
                        Service(
                            service_id="massage-1010",
                            name="Full Body Relaxation Massage",
                            price=30.00,
                            duration=3,
                        ),
                        Service(
                            service_id="cleaning-909",
                            name="Deep Cleaning & Sanitation",
                            price=23.25,
                            duration=1,
                        ),
                    ],
                    total_amount=113.25,
                ),
            ],
            loyalty_points=133,
            preferred_professional="jhon duo",
            communication_preferences=CommunicationPreferences(
                email=True, sms=False, push_notifications=True
            ),
            home_profile=HomeProfile(
                type="home",
                surface=180,
                location="123 Main St",
                classification= "villa",
                interests=["cleaning", "babysiting"],
            ),
            scheduled_appointments={},
        )
