
# Team Payroll
team = [
    {"name": "mina", "age": 23},
    {"name": "omid", "age": 36}
]
base_salary = 3200
bonus = 450
tax_percent = 5
# Test commit: added comment
for member in team:
    member_name = member["name"]
    member_age = member["age"]

    if member_age < 25:
        member_level = "Junior"
    elif member_age <= 34:
        member_level = "mid_level"
    else:
        member_level = "senior"

    total_salary = base_salary + bonus
    tax_amount = total_salary * tax_percent/100
    net_salary = total_salary - tax_amount

    print(f"{member_name} is {member_age} years old, is a {member_level} and net_salary after {tax_percent}% tax is ${net_salary}.")
