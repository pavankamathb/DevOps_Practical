employees = []


def add_employee():

    employee_id = input("Enter Employee ID: ")
    employee_name = input("Enter Employee Name: ")
    department = input("Enter Department: ")

    employee = {
        "id": employee_id,
        "name": employee_name,
        "department": department
    }

    employees.append(employee)

    print("Employee added successfully!")


def view_employees():

    if len(employees) == 0:

        print("No employees found.")

    else:

        for employee in employees:

            print("--------------------")
            print("ID:", employee["id"])
            print("Name:", employee["name"])
            print("Department:", employee["department"])


while True:

    print("\nEMPLOYEE MANAGEMENT SYSTEM")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        add_employee()

    elif choice == "2":

        view_employees()

    elif choice == "3":

        break

    else:

        print("Invalid choice")