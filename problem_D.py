
employees = [
    (1, "Tanvir", 30000),
    (2, "Rahim", 25000),
    (3, "Karim", 40000)
]

def calculate_annual_salary(employee_list):
    annual_salary_dict = {}

    for emp_id, name, monthly_salary in employee_list:
        annual_salary = monthly_salary * 12
        annual_salary_dict[emp_id] = annual_salary

    return annual_salary_dict


def find_highest_salary(annual_dict):
    highest_paid = max(annual_dict, key=annual_dict.get)
    return highest_paid


# Step 1
annual_salaries = calculate_annual_salary(employees)

# Step 2
highest_salary_employee = find_highest_salary(annual_salaries)

print("Annual Salaries: ", annual_salaries)
print("Employee with Highest Annual Salary:", highest_salary_employee)