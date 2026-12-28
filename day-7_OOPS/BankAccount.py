class BankAccount:
    def __init__(self,account_holder,account_number,account_balance,employee_salary):
        self.account_holder=account_holder
        self.account_number=account_number
        self.account_balance=account_balance
        self.employee_salary=employee_salary
    def annual_salary(self):
        self.salary=12*self.employee_salary 
        return self.salary
    def display(self):
        print(self.account_holder)
        print(self.annual_salary())
        print()

b1=BankAccount("Hari",19,500000,100000)
b1.display()           