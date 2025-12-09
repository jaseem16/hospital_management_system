import json
import os
from datetime import datetime

DB_FILE = "hospital_db.json"

class HospitalSystem:

    def __init__(self):
        if not os.path.exists(DB_FILE):
            with open(DB_FILE, "w") as f:
                json.dump({"patients": {}, "doctors": {}, "appointments": [], "bills": []}, f)

    def load_data(self):
        with open(DB_FILE, "r") as f:
            return json.load(f)

    def save_data(self, data):
        with open(DB_FILE, "w") as f:
            json.dump(data, f, indent=4)

    # ===== PATIENT MANAGEMENT =====
    def add_patient(self):
        data = self.load_data()
        pid = input("Enter Patient ID: ")
        if pid in data["patients"]:
            print("Patient ID already exists!")
            return

        name = input("Enter Patient Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")

        data["patients"][pid] = {
            "name": name,
            "age": age,
            "gender": gender,
            "history": []
        }

        self.save_data(data)
        print(f"Patient '{name}' added successfully!")

    def update_patient(self):
        data = self.load_data()
        pid = input("Enter Patient ID to update: ")
        if pid not in data["patients"]:
            print("Patient not found!")
            return

        name = input("Enter new name: ")
        age = input("Enter new age: ")
        gender = input("Enter new gender: ")

        data["patients"][pid].update({
            "name": name,
            "age": age,
            "gender": gender
        })

        self.save_data(data)
        print("Patient updated successfully!")

    def delete_patient(self):
        data = self.load_data()
        pid = input("Enter Patient ID to delete: ")
        if pid in data["patients"]:
            name = data["patients"][pid]["name"]
            del data["patients"][pid]
            self.save_data(data)
            print(f"Patient '{name}' deleted successfully!")
        else:
            print("Patient not found!")

    def view_patients(self):
        data = self.load_data()
        if not data["patients"]:
            print("No patients found.")
            return
        print("\n--- Patients List ---")
        print("{:<10} {:<20} {:<5} {:<10}".format("ID","Name","Age","Gender"))
        for pid, info in data["patients"].items():
            print("{:<10} {:<20} {:<5} {:<10}".format(pid, info["name"], info["age"], info["gender"]))

    # ===== DOCTOR MANAGEMENT =====
    def add_doctor(self):
        data = self.load_data()
        did = input("Enter Doctor ID: ")
        if did in data["doctors"]:
            print("Doctor ID already exists!")
            return

        name = input("Enter Doctor Name: ")
        specialty = input("Enter Specialty: ")

        data["doctors"][did] = {
            "name": name,
            "specialty": specialty
        }

        self.save_data(data)
        print(f"Doctor '{name}' added successfully!")

    def view_doctors(self):
        data = self.load_data()
        if not data["doctors"]:
            print("No doctors found.")
            return
        print("\n--- Doctors List ---")
        print("{:<10} {:<20} {:<15}".format("ID","Name","Specialty"))
        for did, info in data["doctors"].items():
            print("{:<10} {:<20} {:<15}".format(did, info["name"], info["specialty"]))

    # ===== APPOINTMENTS =====
    def schedule_appointment(self):
        data = self.load_data()
        pid = input("Enter Patient ID: ")
        did = input("Enter Doctor ID: ")

        if pid not in data["patients"]:
            print("Patient not found!")
            return
        if did not in data["doctors"]:
            print("Doctor not found!")
            return

        date = input("Enter Appointment Date (YYYY-MM-DD): ")
        time = input("Enter Appointment Time (HH:MM): ")

        appointment = {
            "patient_id": pid,
            "doctor_id": did,
            "date": date,
            "time": time
        }

        data["appointments"].append(appointment)
        self.save_data(data)
        print("Appointment scheduled successfully!")

    def view_appointments(self):
        data = self.load_data()
        if not data["appointments"]:
            print("No appointments found.")
            return
        print("\n--- Appointments ---")
        print("{:<10} {:<10} {:<15} {:<5}".format("PatientID","DoctorID","Date","Time"))
        for a in data["appointments"]:
            print("{:<10} {:<10} {:<15} {:<5}".format(a["patient_id"], a["doctor_id"], a["date"], a["time"]))

    # ===== BILLING =====
    def add_bill(self):
        data = self.load_data()
        pid = input("Enter Patient ID: ")
        if pid not in data["patients"]:
            print("Patient not found!")
            return

        amount = float(input("Enter Bill Amount: "))
        description = input("Enter Description: ")

        bill = {
            "patient_id": pid,
            "amount": amount,
            "description": description,
            "date": str(datetime.now())
        }

        data["bills"].append(bill)
        self.save_data(data)
        print("Bill recorded successfully!")

    def view_bills(self):
        data = self.load_data()
        if not data["bills"]:
            print("No bills found.")
            return
        print("\n--- Bills ---")
        print("{:<10} {:<10} {:<10} {:<20}".format("PatientID","Amount","Description","Date"))
        for b in data["bills"]:
            print("{:<10} {:<10} {:<10} {:<20}".format(b["patient_id"], b["amount"], b["description"], b["date"]))
