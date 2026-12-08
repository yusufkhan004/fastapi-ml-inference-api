from pydantic import BaseModel


class Address(BaseModel):
    # room_no: int
    # landmark: str
    city: str
    state: str
    pincode: str = '887987'

class Patient(BaseModel):
    name: str
    gender:str
    address:Address


address_dict = {'city':'mumbai', 'state':'maharashtra'}

address1 = Address(**address_dict)

patient_dict = {'name':'rajesh', 'gender':'M', 'address': address1}

patient1 = Patient(**patient_dict)

print(patient1)
print(patient1.address)

print("______________________________________")
# for dict
temp_dict = patient1.model_dump()
print(temp_dict)
print(type(temp_dict))

print("______________________________________")
#for json 
temp_json = patient1.model_dump_json()
print(temp_json)
print(type(temp_json))

print("______________________________________")
#for include
temp_json_include = patient1.model_dump_json(include=['address'])
print(temp_json_include)
print(type(temp_json_include))

print("______________________________________")
#for exclude
temp_json_exclude = patient1.model_dump_json(exclude={'address':['state']})
print(temp_json_exclude)
print(type(temp_json_exclude))

print("______________________________________")
#for exclude_unset -> if the value is not set during object creation it will not shown, default value will be neglected
temp_dict_exclude_unset = patient1.model_dump(exclude_unset=True)
print(temp_dict_exclude_unset)
print(type(temp_dict_exclude_unset))

