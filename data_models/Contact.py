from pydantic import BaseModel


class Contact(BaseModel):
    id: str
    name: str
    phone: str
    email: str