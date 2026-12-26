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


# NEW FEATURE
def search_employee():

    search_id = input("Enter Employee ID to search: ")

    employee_found = False

    for employee in employees:

        if employee["id"] == search_id:

            print("Employee Found!")
            print("Name:", employee["name"])
            print("Department:", employee["department"])

            employee_found = True

            break

    if employee_found == False:

        print("Employee not found.")


while True:

    print("\nEMPLOYEE MANAGEMENT SYSTEM")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        add_employee()

    elif choice == "2":

        view_employees()

    elif choice == "3":

        search_employee()

    elif choice == "4":

        break

    else:

        print("Invalid choice")