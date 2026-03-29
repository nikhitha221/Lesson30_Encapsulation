class Myclass():
    __privatevariable = 7

    def __privatemethod(self):
        print("This is a private method")

    def hello(self):
        print("The private variable is: ", Myclass.__privatevariable)

object = Myclass()
object.hello()
object.__privatemethod()
print(Myclass.__privatevariable)