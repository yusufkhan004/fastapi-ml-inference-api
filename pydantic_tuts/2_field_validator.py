from pydantic import BaseModel, EmailStr, Field, AnyUrl, field_validator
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
    contact_details: Dict[str, str]

    @field_validator('name', mode='after') #after is default
    @classmethod
    def name_validator(cls, value):
        return value.upper()            

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domain = ['hdfc.com', 'icici.com']
        #abc@gmail.com
        domain_name = value.split('@')[-1]
        if(domain_name not in valid_domain):
            raise ValueError('Not a valid domain') 
        return value

    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls ,value):
        if 0<value< 100:
            return value
        raise ValueError('Age should be between 0 and 100')
    
patient_info = {
    'name': 'Nitish',
    'email': 'nitish@hdfc.com', 
    'linkedin_url': 'http://abc.com',
    'age':'30', 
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