# Nexa Home Service Customer Agent

This project implements an AI-powered customer home service agent for Nexa on-demand home service, The agent is designed to provide excellent customer service, assist customers with service selection, manage orders, schedule services, and offer personalized recommendations.

## Overview

The Nexa On-demand Home Service Agent is designed to provide a seamless and personalized shopping experience for customers. It leverages Gemini to understand customer needs, offer tailored service recommendations, manage orders, and schedule services. The agent is designed to be friendly, empathetic, and highly efficient, ensuring that customers receive the best possible service.

## Agent Details

The key features of the Nexa Service Agent include:

| Feature            | Description             |
| ------------------ | ----------------------- |
| _Interaction Type_ | Conversational          |
| _Complexity_       | Intermediate            |
| _Agent Type_       | Single Agent            |
| _Components_       | Tools, Multimodal       |
| _Vertical_         | Retail                  |

### Agent Architecture

![On-demand Service Agent Workflow](nexa_service_workflow.png)

The agent is built using a multi-modal architecture, It mocks interactions with various tools and services, including a service catalog, inventory management, order processing, and appointment scheduling systems. The agent also utilizes a session management system to maintain context across interactions and personalize the customer experience.

It is important to notice that this agent is not integrated to an actual backend and the behaviour is based on mocked tools.

### Key Features

- **Personalized Customer Assistance:**
  - Greets returning customers by name and acknowledges their purchase history.
  - Maintains a friendly, empathetic, and helpful tone.
- **Service Identification and Recommendation:**
  - Assists customers in identifying service, even from vague descriptions.
  - Provides tailored service recommendations based on identified customer needs, and location (e.g., Las Vegas, NV).
  - Offers alternatives to items in the customer's cart if better options exist.
- **Order Management:**
  - Accesses and displays the contents of a customer's shopping cart.
  - Modifies the cart by adding and removing items based on recommendations and customer approval.
  - Informs customers about services and promotions.
- **Upselling and Service Promotion:**
  - Handles inquiries about pricing and discounts, including competitor offers.
  - Requests manager approval for discounts when necessary.
- **Appointment Scheduling:**
  - Schedules appointments for services.
  - Checks available time slots and presents them to the customer.
  - Confirms appointment details and sends a confirmation/calendar invite.
- **Customer Support and Engagement:**
  - Sends via sms or email plant care instructions relevant to the customer's purchases and location.
  - Offers a discount QR code for future in-store purchases to loyal customers.
- **Tool-Based Interactions:**
  - The agent interacts with the user using a set of tools.
  - The agent can use multiple tools in a single interaction.
  - The agent can use the tools to get information and to modify the user's transaction state.
- **Evaluation:**
  - The agent can be evaluated using a set of test cases.
  - The evaluation is based on the agent's ability to use the tools and to respond to the user's requests.

#### Tools

The agent has access to the following tools:

- `approve_discount(type: str, value: float, reason: str) -> str`: Approves a discount (within pre-defined limits).
- `sync_ask_for_approval(type: str, value: float, reason: str) -> str`: Requests discount approval from a manager.
- `update_salesforce_crm(customer_id: str, details: str) -> dict`: Updates customer records in Salesforce.
- `access_cart_information(customer_id: str) -> dict`: Retrieves the customer's cart contents.
- `modify_cart(customer_id: str, items_to_add: list, items_to_remove: list) -> dict`: Updates the customer's cart.
- `get_service_recommendations(service_type: str, customer_id: str) -> dict`: Suggests suitable services.
- `check_service_availability(service_id: str, pro_id: str) -> dict`: Checks service availability.
- `schedule_home_service(customer_id: str, date: str, time_range: str, details: str) -> dict`: Books a home service appointment.
- `get_available_service_times(date: str) -> list`: Retrieves available time slots.
- `send_care_instructions(customer_id: str, plant_type: str, delivery_method: str) -> dict`: Sends service care information.
- `generate_qr_code(customer_id: str, discount_value: float, discount_type: str, expiration_days: int) -> dict`: Creates a discount QR code.

## Setup and Installations

### Prerequisites

- Python 3.10+
- uv (for dependency management)
- Google ADK SDK (installed via uv)
- Google Cloud Project (for Vertex AI Gemini integration)

### Installation
1.  **Prerequisites:**

    Install uv for dependency management:
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

1.  Clone the repository:

    ```bash
    git clone https://github.com/nos1984/nexa_service.git
    cd ../nexa-service
    ```

    For the rest of this tutorial **ensure you remain in the `../nexa-service` directory**.

2.  Install dependencies:

    ```bash
    uv sync
    ```

3.  Set up Google Cloud credentials:

    - You can use a Gimini apiKey 
    - Set the `GOOGLE_API_KEY` and set the `GOOGLE_GENAI_USE_VERTEXAI` to 0 
              or
    - Use Google Cloud project with Vertex AI API enabled in your project.
    - Set the `GOOGLE_GENAI_USE_VERTEXAI`, `GOOGLE_CLOUD_PROJECT`, and `GOOGLE_CLOUD_LOCATION` environment variables. You can set them in your `.env` file or directly in your shell. Alternatively you can edit [nexa_service/config.py](./nexa_service/config.py)

    ```bash
    export GOOGLE_CLOUD_PROJECT=YOUR_PROJECT_NAME_HERE
    export GOOGLE_GENAI_USE_VERTEXAI=1
    export GOOGLE_CLOUD_LOCATION=us-central1
    ```

## Running the Agent

You can run the agent using the ADK commant in your terminal.
from the root project directory:

1.  Run agent in CLI:

    ```bash
    adk run nexa_service
    ```

2.  Run agent with ADK Web UI:
    ```bash
    adk web
    ```
    Select the nexa_service from the dropdown

### Example Interaction

Here's a quick example of how a user might interact with the agent:

**User:**:
hi there

**Agent**:
Hey Alex, I see you've been a Nexa Home service customer for a couple of years now - we appreciate your business! I also see you have a few things in your cart already. How can I help you get your service growing today?

**User**:
Yeah, so I’m a bit confused. I just signed up for some…uh…childcare activities and learning kits for the kids. The materials just say ‘early learning essentials’ on them. I totally forgot to check whether I had the right resources at home, so I’m putting together an order now. The problem is, I’m not sure if the activity kit and learning materials I picked out are actually the right ones for their age and needs.

I understand — it can be tricky when you’re not entirely sure what will work best for the kids! Let’s figure it out together. We’ll make sure they get exactly what they need. To help me guide you better, would you be willing to share a quick photo or video of the activities or materials you picked out? That will help me check if they’re appropriate for the children’s age and needs.

**User**:
Sure, how do I do that?

## Evaluating the Agent

Evaluation tests assess the overall performance and capabilities of the agent in a holistic manner.

**Steps:**

1.  **Run Evaluation Tests:**

    ```bash
    uv sync --dev
    
    uv run pytest eval
    or
    uv run -m pytest eval
    ```

    - This command executes all test files within the `eval` directory.

## Unit Tests

Unit tests focus on testing individual units or components of the code in isolation.

**Steps:**

1.  **Run Unit Tests:**

    ```bash
    uv run pytest tests/unit
    or
    uv run -m pytest tests/unit
    ```

    - This command executes all test files within the `tests/unit` directory.

## Configuration

You can find further configuration parameters in [nexa_service/config.py](./nexa_service/config.py). This incudes parameters such as agent name, app name and llm model used by the agent.

## Deployment on Google Agent Engine