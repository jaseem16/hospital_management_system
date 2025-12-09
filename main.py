from hospital import HospitalSystem

hs = HospitalSystem()

while True:
    print("\n===== Hospital Management System =====")
    print("1. Add Patient")
    print("2. Update Patient")
    print("3. Delete Patient")
    print("4. View Patients")
    print("5. Add Doctor")
    print("6. View Doctors")
    print("7. Schedule Appointment")
    print("8. View Appointments")
    print("9. Add Bill")
    print("10. View Bills")
    print("11. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        hs.add_patient()
    elif choice == "2":
        hs.update_patient()
    elif choice == "3":
        hs.delete_patient()
    elif choice == "4":
        hs.view_patients()
    elif choice == "5":
        hs.add_doctor()
    elif choice == "6":
        hs.view_doctors()
    elif choice == "7":
        hs.schedule_appointment()
    elif choice == "8":
        hs.view_appointments()
    elif choice == "9":
        hs.add_bill()
    elif choice == "10":
        hs.view_bills()
    elif choice == "11":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")
