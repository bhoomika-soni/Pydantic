from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int 
    weight: float
    height: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]


    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height**2), 2)
        return bmi

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.height)
    print(patient.married)
    print(patient.allergies)
    print('BMI', patient.bmi)
    print('Updated')


patient_info = {'name' : 'blah' , 'email': 'abc@email.com','linkedin_url':'http://linkedin.com/1234', 'age' : 21,'weight':65, 'height':1.72, 'married' : False, 'allergies':['pollen', 'dust'], 'contact_details':{ 'phone':'234567544'}}

patient1 = Patient(**patient_info)
update_patient_data(patient1)
