class Computer():
    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print("The value of the maximum price is: {}".format(self.__maxprice))

    def setmaxprice(self, price):
        self.__maxprice = price

object = Computer()
object.sell()

object.__maxprice = 1000
object.sell()

object.setmaxprice (1000)
object.sell()