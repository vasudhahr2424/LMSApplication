class Father:
    def work(self):
        print("Father is working")
class Mother:
    def work(self):
        print("Mother is working")

class child(Father,Mother):
    pass
c=child() 
c.work() 