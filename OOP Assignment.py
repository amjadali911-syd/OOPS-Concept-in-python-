class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name

    def calculate_salary(self):
        pass

    def display_info(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, base_salary, bonus):
        super().__init__(emp_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus

    def display_info(self):
        print("Full-Time Employee")
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.calculate_salary())


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, hourly_rate, hours_worked):
        super().__init__(emp_id, name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        print("Part-Time Employee")
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.calculate_salary())


class Contractor(Employee):
    def __init__(self, emp_id, name, daily_rate, days_worked):
        super().__init__(emp_id, name)
        self.daily_rate = daily_rate
        self.days_worked = days_worked

    def calculate_salary(self):
        return self.daily_rate * self.days_worked

    def display_info(self):
        print("Contractor")
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.calculate_salary())


# Objects
emp1 = FullTimeEmployee(1, "Ali", 50000, 10000)
emp2 = PartTimeEmployee(2, "Ahmed", 500, 40)
emp3 = Contractor(3, "Sara", 2000, 15)

# Polymorphism
employees = [emp1, emp2, emp3]

for emp in employees:
    emp.display_info()
    print("----------------")