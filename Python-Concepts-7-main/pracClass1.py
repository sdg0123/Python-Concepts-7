class Student:
    name = ""
    roll_number = 0

    def display(self):
        print("name:",self.name)
        print("roll number:",self.roll_number)

s1 = Student()
s1.name = "prince"
s1.roll_number = 30
s1.display()


class Employee:
    name = ""
    emp_id = 0
    emp_company = ""
    emp_salary = 0

    def show(self):
        print("name:",self.name)
        print("employee id:",self.emp_id)
        print("employee company:",self.emp_company)
        print("employee salary:",self.emp_salary)

e1 = Employee()
e1.name = "prince"
e1.emp_id = "yadavprince"
e1.emp_company = "apple"
e1.emp_salary = 1500000
e1.show()
