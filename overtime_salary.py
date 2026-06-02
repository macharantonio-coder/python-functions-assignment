def calculate_overtime_salary(base_salary, total_hours_worked):
    if total_hours_worked > 40:
        overtime_hours = total_hours_worked - 40
        overtime_pay = overtime_hours * 50000
        return base_salary + overtime_pay

    return base_salary


print(calculate_overtime_salary(5000000, 45))