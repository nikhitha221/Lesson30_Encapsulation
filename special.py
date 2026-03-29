class point():
    def __init__ (self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__ (self):
        return "({0}, {1})" .format(self.x, self.y)
    
p1 = point()
p2 = point(4, 5)
p3 = point(6, 7)

print(p1)
print(p2)
print(p3)