name = "Krishma"
age = 35
is_student = True

print(name,age,is_student)

Country = "Italy"
population = 60360000
is_eu_member = True
print(Country, population, is_eu_member)

Number1 = 10
Number2 = 5
sum_result = Number1 + Number2
print("Sum:", sum_result)

First_name = "Krishma"
Last_name = "Khaliq"
Full_name = First_name + " " + Last_name
print("Full Name:", Full_name)

product_name = "Laptop"
product_price = 1200.50
in_stock = True
print(f"Product: {product_name}, Price: ${product_price}, In Stock: {in_stock}")
total_cost = product_price * 2
print("Total Cost for 2 units:", total_cost)

radius = 7
pi = 3.14159
circumference = 2 * pi * radius
area = pi * radius ** 2
print("Circumference:", circumference)

birth_year = 1990
current_year = 2025
age = current_year - birth_year
city = "Torino"
print("Age:", age)
print(f"My name is {name}, I am {age} years old, I live in {city}, and my date of birth is {birth_year}.")

temperature_celsius = 25
temperature_fahrenheit = (temperature_celsius * 9/5) + 32
print(f"{temperature_celsius}°C is equal to {temperature_fahrenheit}°F")

yearly_salary = 60000
monthly_salary = yearly_salary / 12
print("Monthly Salary:", monthly_salary)

square_side = 4
square_area = square_side ** 2
square_perimeter = 4 * square_side
print("Square Area:", square_area)
print("Square Perimeter:", square_perimeter)

def print_name_age(name, age):
    print(f"Name: {name}, Age: {age}")
print_name_age("Krishma", 35)
print_name_age("Khaliq", 45)

number1 = 15
multiplies_by_3 = number1 * 3
print("Number multiplied by 3:", multiplies_by_3)   

def check_even_odd(number):
    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")
check_even_odd(10)
check_even_odd(3)

largest_number = max(10, 25, 7, 30, 15)
print("Largest Number:", largest_number)


original_string = " Python programming is awesome! "

stripped_string = original_string.strip()
print(f"Stripped string: '{stripped_string}'")

length = len(stripped_string)
print(f"Length of string: {length}")

uppercase_string = stripped_string.upper()
print(f"Uppercase string: {uppercase_string}")


replaced_string = stripped_string.replace("awesome", "powerful")
print(f"Replaced string: {replaced_string}")

extracted_username = before_at = "krishma.khaliq"
print(f"Extracted username: {extracted_username}")

extracted_domain = after_at = "example.com"
print(f"Extracted domain: {extracted_domain}")

print_formatted_email = f"{extracted_username}@{extracted_domain}"
print(f"Formatted email: {print_formatted_email}")


x = 10
y = 3

addition_result = x + y
print(f"Addition ({x} + {y}):{addition_result}")


subtraction_result = x - y
print(f"Subtraction ({x} - {y}):{subtraction_result}")


multiplication_result = x * y
print(f"Multiplication ({x} * {y}):{multiplication_result}")


division_result = x / y
print(f"Division ({x} / {y}):{division_result}")

modulo_result = x % y
print(f"Modulo ({x} % {y}):{modulo_result}")



counter = 0
print(f"Initial value: {counter}")
counter = counter + 1
counter = counter + 1
counter = counter + 1
print(f"Value after 3 increments: {counter}")

counter = counter - 1
counter = counter - 1
print(f"Value after 2 decrements: {counter}")

print(f"\nFinal Result: {counter}")










