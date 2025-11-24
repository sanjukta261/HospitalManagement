from services.loader import load_patients
from services.analyzer import get_patient_count
from services.reporter import print_patient_report

def main():
    patients = load_patients()
    print_patient_report(patients)
    print("Total patients:", get_patient_count(patients))

if __name__=='__main__':
    main()
