class Tom:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"I am a Cat my name is {self.name} and I am {self.age} years old")

class Jerry:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"I am a Mouse my name is {self.name} and I am {self.age} years old")

cat1 = Tom("Tom", 8)
cat1.info()
mouse1 = Jerry("Jerry", 2.5)
mouse1.info()
