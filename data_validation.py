from multiprocessing import Value
from pydantic import AnyUrl, BaseModel, EmailStr , Field , field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name : Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient', examples=['Nitish', "Amit"])]
    email : EmailStr
    linked_in_url : AnyUrl
    age : int = Field(gt=0, lt=100)
    weight: Annotated[float, Field(gt=0, strict=True)] 
    height: float
    address: Address
    married : Annotated[bool, Field(default=None, description="Is the patient married or not?")]
    allergies : Optional[List[str]] = None
    contact_details : Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError("Not a valid domain")
        
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100')
        
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height**2), 2)
        return bmi

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('BMI', patient.bmi)
    print(patient.address)
    print("Inserted")

address_dict = {"city": "gurgaon", 'state': 'haryana', 'pin': '122001'}
ad1 = Address(**address_dict)

patient_info = {'name': 'Saurabh', 'email' : 'abc@hdfc.com', 'linked_in_url': 'https://linkedin.com', 'age': 65, 'weight': 75.2, 'height': 1.72, 'address': ad1, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details' : {'email': 'abc@gmail.com', 'phone': '1236547', 'emergency': '12365'}}

p1 = Patient(**patient_info)
insert_patient_data(p1)

temp = p1.model_dump()
temp1 = p1.model_dump_json(include=['name'], exclude={'address': ['state']})
print(temp)
print(temp1)
