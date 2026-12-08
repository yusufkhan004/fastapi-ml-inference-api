from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

class Patient(BaseModel):
    id: Annotated[str, Field(..., description = "ID of the patient", examples=['P001'])]
    name: Annotated[str, Field(..., description = "Name of the patient")]
    city: Annotated[str, Field(..., description = "city where patient is living")]
    age:Annotated[int, Field(..., description = "Age of the patient")]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description = "gender of the patient")]
    height: Annotated[float, Field(..., gt=0, description = "height of the patient in mtrs")]
    weight:Annotated[float, Field(..., gt=0, description = "Weight of the patient in kgs")]

    @computed_field
    @property
    def bmi(self) -> float:
        return round((self.weight/(self.height)**2),2)

    @computed_field
    @property
    def verdict(self) -> str:
        if(self.bmi < 18.5):
            return 'Underweight'
        elif self.bmi < 25:
            return 'normal'
        elif self.bmi < 30:
            return 'Normal'
        else:
            return 'Obese'

                
class UpdatePatient(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female', 'others']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]
                
    
# patient_info = {'name': 'nitish', 'age':34}

# patient1 = Patient(**patient_info)

# def insert_patient_data(patient: Patient):
#     print(patient.name)
#     print(patient.age)
#     print('Inserted')

# insert_patient_data(patient1)
app = FastAPI()



# opens a file named patient.json in read-only mode and assigns it to the variable f. Using the with statement ensures 
# Python automatically closes the file once you finish reading from it
def load_data():
    with open('patients.json', 'r') as f:  
        data = json.load(f)
    return data    

def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f)


@app.get("/")
async def hello():
    return {'message': 'Patient Management System APIs'}

@app.get("/about")
async def about():
    return {'message':'A fully function API to manage your patient record'}

@app.get("/View")
def view():
    data = load_data()
    return data

@app.get("/patient/{patient_id}")
def view_patient(patient_id:str = Path(..., description='ID of the patient in the DB', examples='PXXX')):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail = 'Patient not found')

@app.get("/sort")
def sort_patient(sort_by:str = Query(..., description='Sort on the basis of height and weight'), 
                 order:str = Query('asc', description='sort by asc or desc')):
    valid_field = ['height', 'weight', 'bmi']

    if sort_by not in valid_field:
        raise HTTPException(status_code=400, detail=f'Invalid field selected from {valid_field}')

    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid order between asc and desc')
    
    data = load_data()
    sort_order = True if order=='desc' else False
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)

    return sorted_data

@app.post('/create')
def create_patient(patient: Patient):
    #load existing data in json
    data = load_data()
    #check if patient data already exists
    if patient.id in data:
        raise HTTPException(status_code= 400, detail = 'Patient already exists')
    #new patient add to db
    data[patient.id]=patient.model_dump(exclude='id')

    #save info to json file
    save_data(data)
    return JSONResponse(status_code=201, content={'message':'Patient created successfully'})

@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, update_patient: UpdatePatient):

    data = load_data()

    if(patient_id not in data):
        raise HTTPException(status_code=404, detail = 'Patient not found')

    existing_patient_info = data[patient_id]

    updated_patient_dict = update_patient.model_dump(exclude_unset=True)

    for key, value in updated_patient_dict.items():
        existing_patient_info[key] = value

    #     existing_patient_info -> pydantic object -> update bmi + verdict
    # -> pydantic object -> dict
    existing_patient_info['id'] = patient_id
    patient_pydantic_obj = Patient(**existing_patient_info)
    existing_patient_info = patient_pydantic_obj.model_dump(exclude='id')

    #add the dict into data
    data[patient_id] = existing_patient_info 

    #save
    save_data(data)
    return JSONResponse(status_code=200, content={'message':'Patient Updated successfully'})
    

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id : str):

    #load_data
    data = load_data()

    if(patient_id not in data):
        raise HTTPException(status_code=404, detail = 'Patient not found')

    del data[patient_id]

    save_data(data)
    return JSONResponse(status_code=200, content={'message':'Patient Deleted successfully'})

