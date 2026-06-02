def calculate_loyalty_points(total_transaction, member_status):
    if member_status is False:
        return 0

    return total_transaction // 20000


print(calculate_loyalty_points(250000, True))