from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict


class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('patient older than 60 must have an emergency contact')
        return model

    
def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print('Updated')


patient_info = {'name' : 'blah' , 'email': 'abc@icici.com','linkedin_url':'http://linkedin.com/1234', 'age' : '65', 'weight':65, 'married' : False, 'allergies':['pollen', 'dust'], 'contact_details':{ 'phone':'234567544', 'emergency': '2345678'}}

patient1 = Patient(**patient_info)
update_patient_data(patient1)