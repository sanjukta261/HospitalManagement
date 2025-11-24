import csv
from models.patient import Patient

def load_patients():
    patients=[]
    with open('data/patients.csv') as f:
        reader=csv.DictReader(f)
        for r in reader:
            patients.append(Patient(r['id'], r['name'], r['age'], r['disease']))
    return patients
