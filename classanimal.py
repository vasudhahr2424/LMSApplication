class Animal:
    def __init__(self):
        print("This is animal class")
class Dog(Animal):
    def __init__(self):
        super().__init__()

d=Dog()