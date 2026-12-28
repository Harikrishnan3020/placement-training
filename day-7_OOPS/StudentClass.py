class student:
    def __init__(self,name,roll,department):
        self.name=name
        self.roll=roll
        self.department=department

    def display(self):
        print("Name:",self.name)
        print("Roll:",self.roll)
        print("Department:",self.department)
s1=student("Hari",19,"AIML")
s2=student("ku",39,"AIML")
s1.display()
s2.display()
        