import logging
import uuid

from locust import HttpUser, task, between
from faker import Faker

fake = Faker()

class ContactUser(HttpUser):

    host = "http://127.0.0.1:8000"
    wait_time = between(1, 3)

    @task(2)
    def create_contact(self):
        contact_id = str(uuid.uuid4())
        payload = {
            "id": contact_id,
            "name": fake.name(),
            "phone": fake.phone_number(),
            "email": fake.email()
        }
        # Just call directly — Locust records response time & status
        response = self.client.post("/contacts", json=payload)
        if response.status_code != 200:
            # You can still log failures manually if you want
            logging.error(f"POST failed: {response.status_code} {response.text}")

    @task(1)
    def list_contacts(self):
        response = self.client.get("/contacts")
        if response.status_code != 200:
            logging.error(f"GET /contacts failed: {response.status_code}")
