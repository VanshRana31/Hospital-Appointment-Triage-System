🏥 Hospital Appointment & Triage System
Data Structures Lab – Capstone Assignment 5 (B.Tech – CSE)
Python | Queues | Stacks | Linked Lists | Hash Tables | Min-Heap
📌 Project Overview
This project implements a Hospital Appointment & Triage System using core Data Structures taught in DSA. It simulates a real OPD environment where patients can:
Register themselves
Book routine appointments
Enter emergency triage
Doctors have slot schedules
Hospital staff can serve next patient (emergency first)
Last actions can be undone
The system runs as a console-based application and follows the exact structure required in the assignment.
🎯 Objectives
To apply multiple data structures in a real-world workflow.
To understand priority handling using heaps.
To implement scheduling, queues, hashing, and undo operations.
To analyze time and space complexity.
🛠️ Features Implemented
✔ 1. Patient Registration
Uses Hash Table (Python dict) to store patient records.
Fast lookup: O(1) average.
✔ 2. Doctor Schedule (Singly Linked List)
Each doctor contains a linked list of slots:
slotId → time → status → next
Operations:
Add slot
Display all slots
✔ 3. Routine Appointments (Circular Queue)
Fixed-size queue for FIFO patient appointments.
Operations:
Enqueue
Dequeue
Overflow/Underflow handling
✔ 4. Emergency Cases (Min-Heap Priority Queue)
Patients with lower severity value = higher priority.
Operations:
Insert (severity)
Serve emergency (extract-min)
✔ 5. Undo System (Stack)
Every action is logged using a Stack.
Supports undo of:
Register Patient
Slot Added
Routine Booking
Emergency Booking
✔ 6. Serve Next Patient
Order of serving:
Emergency cases (highest priority)
Routine appointments (FIFO)
🧱 Data Structures Used
Purpose	DS Used	Reason
Routine queue	Circular Queue	FIFO, fixed size
Emergency triage	Min-Heap	Priority handling
Patient index	Hash Table	O(1) lookup
Doctor slots	Linked List	Easy insert/delete
Undo actions	Stack	LIFO rollback

🖥️ Menu Options in the Application
1 Register Patient
2 Add Slot
3 Book Routine Appointment
4 Add Emergency Case
5 Serve Next Patient
6 Undo Last Action
7 Show Slots
0 Exit


🔍 Complexity Analysis
Operation	Time Complexity	Space Complexity
Queue Enqueue/Dequeue	O(1)	O(1)
Heap Insert	O(log n)	O(1)
Heap Extract-Min	O(log n)	O(1)
Hash Table Insert/Lookup	O(1) avg	O(n)
Linked List Insert/Delete	O(1)	O(n)
Stack Push/Pop	O(1)	O(n)
Serve Next Patient	O(log n) (due to heap)	O(1)

📘 Learning Outcomes
Implement real-world systems using DS.
Understand priority queues & triage flow.
Combine multiple structures into one application.
Write modular, clean Python code.
Analyze complexities in practical context.
🧑‍💻 Technologies Used
Python 3
VS Code
Git & GitHub