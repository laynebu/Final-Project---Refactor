class Trainer:
    def __init__(self, id, name, specialty, schedule):
        self.id = id
        self.name = name
        self.specialty = specialty
        self.schedule = schedule
    def getId(self):
        return self.id
    def getName(self):
        return self.name
    def getSpecialty(self):
        return self.specialty
    def getSchedule(self):
        return self.schedule
    def clearSchedule(self):
        self.schedule = []
    def addSchedule(self, slot):
        self.schedule.append(slot)