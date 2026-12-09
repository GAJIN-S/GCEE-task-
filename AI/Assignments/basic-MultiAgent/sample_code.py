
def calculate_average(numbers):

    total = 0

    for num in numbers:
        total += num

    return total / len(numbers)


def login(username, password):

    if password == "admin123":
        return "Login successful"

    return "Login failed"


numbers = [10, 20, 30, 40]

print(calculate_average(numbers))
print(login("admin", "admin123"))
