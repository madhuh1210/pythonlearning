
employees = []


def add_employee():
    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))

    employee = {
        "id": emp_id,
        "name": name,
        "department": department,
        "salary": salary
    }

    employees.append(employee)
    print("Employee added successfully!")


def view_employees():
    if len(employees) == 0:
        print("No employees found")
        return

    for employee in employees:
        print(employee)

def search_employee():
    emp_id = int(input("enter id to search:"))
    found = False 
    for employee in employees:
        if employee["id"] == emp_id:
            print(employee)
            found = True
            break
            return 
    if found == False:
        print("Employee not found!")


while True:
    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. search Employee")
    print("4.exit")


    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_employees()

    elif choice == "3":
        search_employee()
        break
    elif choice =="4":
        print("exiting app..")
        break

    else:
        print("Invalid choice. Try again.")

