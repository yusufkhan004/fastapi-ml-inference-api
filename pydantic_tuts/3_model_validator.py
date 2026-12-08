from pydantic import BaseModel, EmailStr, Field, AnyUrl, field_validator, model_validator
from typing import List, Dict, Optional, Annotated
import json

class Patient(BaseModel):
    name:str
    email: EmailStr
    linkedin_url: AnyUrl
    age: int
    weight:float
    married: bool
    allergies: List[str]
    #if age is 60+ then contact details should have emergency phone number
    contact_details: Dict[str, str]

    #mode after and before means, value after type coersion and before type coersion
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model

patient_info = {
    'name': 'nitish',
    'email': 'nitish@gmail.com', 
    'linkedin_url': 'http://abc.com',
    'age':90, 
    'weight': 75.2,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {'email': 'abc@gmail.com', 
                        'phone': '231342342',
                        'emergency': '7654567675'}
    }

patient1 = Patient(**patient_info)

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('Inserted')

insert_patient_data(patient1)