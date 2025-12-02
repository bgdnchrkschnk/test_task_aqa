from fastapi import FastAPI, Request, HTTPException, Response

from data_models.Contact import Contact

app = FastAPI()

# --- In-memory storage ---
contacts = {}

# --- Endpoints ---
@app.get("/contacts")
def list_contacts():
    """Fetch all contacts"""
    return list(contacts.values())

@app.post("/contacts")
def add_contact(contact: Contact):
    """Add a new contact"""
    if contact.id in contacts:
        raise HTTPException(status_code=400, detail="Contact with this ID already exists")
    contacts[contact.id] = contact
    return {"message": "Contact added successfully", "contact": contact}
