from member import Member

BASE_PRICE = 10.0
class pricestrategy:
    def getBasePrice(self):
        return BASE_PRICE
    def getPrice(self, member):
        if member.getMembershipType() == 'student':
            discounted_fee = BASE_PRICE * 0.5
        elif member.getMembershipType() == 'faculty':
            discounted_fee = BASE_PRICE * 0.75
        else:
            discounted_fee = BASE_PRICE
    
        return discounted_fee