# python-basic-assignment
'''Task 1: Variables and Data Types Create variables to store a person's name (string), age (integer), height in meters (float), and whether they are a student (boolean). Print all four values in a single print() statement.

Task 2: String Formatting Using the variables from Task 1, print a sentence in the following format: Name: <name> | Age: <age> | Height: <height> | Student: <is_student>

Task 3: Arithmetic Operations Using the age variable, calculate and print:

Age in months
Age in days (assume 365 days/year)
The remainder when age is divided by 7
Age raised to the power of 2'''

#task1

person_name='Rajkumar'
age=32
height=5.9
is_student=False

#task2
print(f"Name: {person_name} | Age: {age} | Height: {height} | Student: {is_student}")

#task3
year_in_days=365
month_in_days=30
age_in_days=age*year_in_days
age_in_months=age_in_days/month_in_days
print(f"Age in months: {age_in_months}")
print(f"Age in days: {age_in_days}")
print(f"Remainder when age divided by 7: {age%7}")
print(f"Age raised to power of 2: {age**2}")
