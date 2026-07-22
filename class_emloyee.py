class Employee:
    def__init__(self, name,salary):
        self.name=name
        self.__salary=salary
        emp=Employee("fedrich",50000)
        print(emp.name)
        print(emp.__salary)