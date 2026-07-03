employees = [
    {"name": "Олена", "department": "Marketing", "salary": 25000},
    {"name": "Ігор", "department": "IT", "salary": 55000},
    {"name": "Наталія", "department": "Marketing", "salary": 28000},
    {"name": "Олег", "department": "HR", "salary": 22000},
    {"name": "Андрій", "department": "IT", "salary": 48000},
    {"name": "Марія", "department": "IT", "salary": 52000},
]

def get_department_stats(employee_list, target_dept):
    dept_employees_lst = []
    for employee in employee_list:
        if employee["department"] == target_dept:
            dept_employees_lst.append(employee)
        elif dept_employees_lst == "":
            print(f"В відділі {target_dept} немає нікого")
            return
    total_salary = 0
    for employee in dept_employees_lst:
            total_salary += employee["salary"]
    average_salary = total_salary / len(dept_employees_lst)
    top_salary_employee = dept_employees_lst[0]
    for employee in dept_employees_lst:
        if employee["salary"] > top_salary_employee["salary"]:
            top_salary_employee = employee
    print(f"Відділ: {target_dept}")
    print(f"Середня зарплата: {average_salary}")
    print(f"Найвища зарплата: {top_salary_employee['name']} ({top_salary_employee['salary']})")
get_department_stats(employees, "IT")
get_department_stats(employees, "Marketing")
get_department_stats(employees, "HR")