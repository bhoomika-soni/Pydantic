from pydantic import BaseModel

class Address(BaseModel):

    city:str
    state: str
    pin: str

class Patient(BaseModel):

    name:str
    gender: str
    age: int
    address: Address

address_dict = {'city':'Bhopal', "state":'MadhyaPradesh', 'pin':'462041'}

address1 = Address(**address_dict)

Patient_dict = {'name': "blah", 'gender':'female', 'age': 21, 'address':address1}
Patient1 = Patient(**Patient_dict)

print(Patient1)

