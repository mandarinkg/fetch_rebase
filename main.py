class Student():
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getinfo(self):
        return self.name, self.age

    def changeinfo(self, name, age):
        self.name = name
        self.age = age
        return self.name, self.age


pt = Student("Asan", 22)
print(pt.getinfo())
print(pt.changeinfo('Namaz', 21))