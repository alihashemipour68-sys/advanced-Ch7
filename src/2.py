class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __getitem__(self, index):
        if index == 0:
            return self.x
        elif index == 1:
            return self.y

    def __eq__(self, other):
        if (self.x == other[0]) and (self.y == other.y):
            return True

        else:
            return False
    def __add__(self,other):
        x=(self.x+other.x)
        y=(self.y+other.y)
        return x,y

    def __mul__(self,other):
        x=(self.x*other.x)
        y=(self.y*other.y)
        return x,y

    def __str__(self):
        return f"{self.__class__.name}(x={self.x}, y={self.y})"

# ---------------------------
p1 = Point(2, 5)
p2 = Point(3, 1)

print(p1 == p2)
print(p1.__eq__(p2))
print(p1+p2)
print(p1*p2)