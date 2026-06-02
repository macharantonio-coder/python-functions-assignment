def format_address(street, city, province, postal_code):
    return f"Street: {street}, City: {city}, {province} ({postal_code})"


print(format_address(
    "Jl. Merdeka No. 10",
    "Bandung",
    "West Java",
    "40123"
))