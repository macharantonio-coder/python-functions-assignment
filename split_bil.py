def calculate_split_bill(total_bill, number_of_people, tip_percentage):
    total_with_tip = total_bill + (total_bill * tip_percentage / 100)
    return total_with_tip / number_of_people


print(calculate_split_bill(300000, 4, 10))