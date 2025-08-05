class Credit:

    def __init__(self,customer,bank,acc,limit):
        self.customer=customer
        self.bank=bank
        self.acc=acc
        self.limit=limit
        self.balance=0


    def set_customer (self):
        self.customer

    def set_bank(self):
        self.bank

    def set_acc (self):
        self.acc

    def set_limit (self):
        self.limit
    def set_balance(self):
        self.balance


    def get_customer (self):
        return self.customer

    def get_bank(self):
        return self.bank

    def get_acc (self):
        return self.acc

    def get_limit (self):
        return self.limit
    def get_balance(self):
        return self.balance

    # def charge(self,price):
    #     if price+ self.balance >self.limit:
    #       return False                    
    #     else:
    #      self.balance += price 
    #      return True

    # def payment_method(self,amount):
    #     self.balance -= amount
    #     return self.get_balance()
    
    def show (self):
        print ("customer name:",self.get_customer())
        print ("bank:",self.get_bank())
        print ("acc no:",self.get_acc())
        print ("card limit:",self.get_limit())
        # print ("charge:",self.charge(5000))
        # print (self.payment_method(500))