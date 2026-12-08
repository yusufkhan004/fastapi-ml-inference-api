from pydantic import BaseModel


class Address(BaseModel):
    # room_no: int
    # landmark: str
    city: str
    state: str
    pincode: str

class Patient(BaseModel):
    name: str
    gender:str
    address:Address


address_dict = {'city':'mumbai', 'state':'maharashtra', 'pincode':'400089'}

address1 = Address(**address_dict)

patient_dict = {'name':'rajesh', 'gender':'M', 'address': address1}

patient1 = Patient(**patient_dict)

print(patient1)
print(patient1.address)