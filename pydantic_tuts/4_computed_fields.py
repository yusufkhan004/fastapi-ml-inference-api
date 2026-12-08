from pydantic import BaseModel, EmailStr, Field, AnyUrl, field_validator, computed_field
from typing import List, Dict, Optional, Annotated
import json

class Patient(BaseModel):
    name:str
    email: EmailStr
    linkedin_url: AnyUrl
    age: int
    weight:float
    height: float
    married: bool
    allergies: List[str] 
    contact_details: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        return round((self.weight/self.height**2),2)

patient_info = {
    'name': 'nitish',
    'email': 'nitish@gmail.com', 
    'linkedin_url': 'http://abc.com',
    'age':30, 
    'weight': 63,
    'height': 1.60,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {'email': 'abc@gmail.com', 'phone': '231342342'}
    }

patient1 = Patient(**patient_info)

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('BMI', patient.bmi)
    print('Inserted')

insert_patient_data(patient1)