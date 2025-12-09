class Member:
    def __init__(self, id, name, membership_type, active=True, balance=0.0):
        self.id = id
        self.name = name
        self.membership_type = membership_type
        self.active = active
        self.balance = balance
    def getId(self):
        return self.id
    def getName(self):
        return self.name
    def getMembershipType(self):
        return self.membership_type
    def isActive(self):
        return self.active
    def getBalance(self):
        return self.balance
    def setActive(self, active):
        self.active = active
    def addBalance(self, amount):
        self.balance += amount
    def reduceBalance(self, amount):
        self.balance -= amount
