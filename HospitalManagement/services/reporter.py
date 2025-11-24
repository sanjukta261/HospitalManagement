def print_patient_report(patients):
    print("Patient Report:")
    for p in patients:
        print(f"{p.id} - {p.name} ({p.age}) : {p.disease}")
