# main.py
from ds import Patient, ScheduleList, CircularQueue, EmergencyTriage, PatientIndex, UndoStack

def main():
    schedule = ScheduleList()
    routine = CircularQueue(10)   # change size as needed
    emergency = EmergencyTriage()
    patients = PatientIndex()
    undo = UndoStack()

    while True:
        print("\n--- Hospital System ---")
        print("1 Register Patient")
        print("2 Add Slot")
        print("3 Book Routine Appointment")
        print("4 Add Emergency Case")
        print("5 Serve Next Patient")
        print("6 Undo Last Action")
        print("7 Show Slots")
        print("0 Exit")

        try:
            choice = int(input("Enter choice: ").strip())
        except:
            print("Invalid input")
            continue

        if choice == 1:
            pid = int(input("ID: "))
            name = input("Name: ")
            age = int(input("Age: "))
            patients.add(Patient(pid, name, age))
            undo.push(("delPatient", pid))

        elif choice == 2:
            sid = int(input("Slot ID: "))
            t = input("Time: ")
            schedule.addSlot(sid, t)
            undo.push(("delSlot", sid))

        elif choice == 3:
            pid = int(input("Patient ID: "))
            if patients.get(pid) is None:
                print("Patient not registered. Register first.")
            else:
                success = routine.enqueue(pid)
                if success:
                    undo.push(("undoRoutine", pid))

        elif choice == 4:
            pid = int(input("Patient ID: "))
            if patients.get(pid) is None:
                print("Patient not registered. Register first.")
            else:
                sev = int(input("Severity (lower = more severe): "))
                emergency.addEmergency(pid, sev)
                undo.push(("undoEmergency", pid))

        elif choice == 5:
            if emergency.heap:
                sev_pid = emergency.serveEmergency()
                print("Emergency served:", sev_pid)
            else:
                served = routine.dequeue()
                print("Routine served:", served)

        elif choice == 6:
            last = undo.pop()
            print("Undo action:", last)

        elif choice == 7:
            schedule.showSlots()

        elif choice == 0:
            print("Bye")
            break

        else:
            print("Unknown option")

if __name__ == "__main__":
    main()
