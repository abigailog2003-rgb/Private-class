class Computer:
    def __init__(self):
        self.__maxprice = 900
    def sell(self):
        print("selling price is",self.__maxprice)    
    def setmaxprice(self,price):
        self.__maxprice = price
ob = Computer()
ob.sell()
ob.__maxprice =1000
ob.sell()
ob.setmaxprice(1000)
ob.sell()
