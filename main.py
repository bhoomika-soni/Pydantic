from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    name: Annotated[str, Field(max_length = 50, title='Name of the patient', examples=['alex', 'Hayley'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0,lt=110)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=None, description='Is the patient is married or not')]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5) ]
    contact_details: Dict[str, str]


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('Inserted')

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print('Updated')


patient_info = {'name' : 'blah' , 'email': 'abc@email.com','linkedin_url':'http://linkedin.com/1234', 'age' : 21, 'weight':65, 'married' : False, 'allergies':['pollen', 'dust'], 'contact_details':{ 'phone':'234567544'}}

patient1 = Patient(**patient_info)
update_patient_data(patient1)