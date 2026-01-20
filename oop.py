class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def set_age(self, age):
        if 1< age < 100:
            self.age = age
        else:
            print("age must be between 1 and 100")
    def get_age(self, age):
        return age == self.age
p = Person("John", 36)
p.set_age(25)
print(p.get_age(25))
p.set_age(-5)