class FitnessClass:
    def __init__(self, id, name, difficulty, capacity, enrolled_members):
        self.id = id
        self.name = name
        self.difficulty = difficulty
        self.capacity = capacity
        self.enrolled_members = enrolled_members
        self.enrolled_ids = []
    def getId(self):
        return self.id
    def getName(self):          
        return self.name
    def getDifficulty(self):
        return self.difficulty
    def getCapacity(self):
        return self.capacity
    def getEnrolledIds(self):
        self.enrolled_ids = []
        for m in self.enrolled_members:
            self.enrolled_ids.append(m.getId())
        return self.enrolled_ids
    def enrollMember(self, member):
        self.enrolled_members.append(member)
    def unenrollMember(self, member_id):
        self.enrolled_members = [m for m in self.enrolled_members if m.getId() != member_id]
