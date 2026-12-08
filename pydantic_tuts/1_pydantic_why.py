from pydantic import BaseModel, EmailStr, Field, AnyUrl
from typing import List, Dict, Optional, Annotated
import json

class Patient(BaseModel):
    name:Annotated[str, Field(max_length=50, 
                   title='Name of the patient', 
                   description='Give the name of the ' \
                   'patient in less than 50 chars',
                   examples=['Nitish', 'Amit'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: Annotated[int, Field(gt=0, lt=120)]#int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, lt=500, strict=True)] #float = Field(gt=0, lt=500)
    married: Annotated[bool, Field(default= None,
                                   description = 'Is the' \
                                   'patient married or not')]#Optional[bool] = False
    allergies: Annotated[List[str], Field(default=None, 
                                          max_length= 5)] #Optional[List[str]] = None
    contact_details: Optional[Dict[str, str]] = None

patient_info = {
    'name': 'nitish',
    'email': 'nitish@gmail.com', 
    'linkedin_url': 'http://abc.com',
    'age':30, 
    'weight': 75.2,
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
    print('Inserted')

insert_patient_data(patient1)