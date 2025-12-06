# ds.py
import heapq

class Patient:
    def __init__(self, pid, name, age):
        self.id = pid
        self.name = name
        self.age = age

class Slot:
    def __init__(self, slotId, time):
        self.slotId = slotId
        self.time = time
        self.status = "FREE"
        self.next = None

class ScheduleList:
    def __init__(self):
        self.head = None

    def addSlot(self, slotId, time):
        newSlot = Slot(slotId, time)
        newSlot.next = self.head
        self.head = newSlot
        print("Slot added")

    def showSlots(self):
        temp = self.head
        if not temp:
            print("No slots")
            return
        while temp:
            print(f"Slot {temp.slotId} - {temp.time} ({temp.status})")
            temp = temp.next

class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.data = [None] * size
        self.front = -1
        self.rear = -1

    def enqueue(self, x):
        if (self.rear + 1) % self.size == self.front:
            print("Queue Full")
            return False
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear + 1) % self.size
        self.data[self.rear] = x
        print("Routine appointment booked")
        return True

    def dequeue(self):
        if self.front == -1:
            print("Queue Empty")
            return None
        x = self.data[self.front]
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
        return x

class EmergencyTriage:
    def __init__(self):
        self.heap = []

    def addEmergency(self, patientId, severity):
        heapq.heappush(self.heap, (severity, patientId))
        print("Emergency patient added")

    def serveEmergency(self):
        if not self.heap:
            print("No emergency cases")
            return None
        return heapq.heappop(self.heap)

class PatientIndex:
    def __init__(self):
        self.data = {}

    def add(self, patient):
        self.data[patient.id] = patient
        print("Patient registered")

    def get(self, pid):
        return self.data.get(pid, None)

class UndoStack:
    def __init__(self):
        self.stack = []

    def push(self, action):
        self.stack.append(action)

    def pop(self):
        if len(self.stack) == 0:
            print("Nothing to undo")
            return None
        return self.stack.pop()
