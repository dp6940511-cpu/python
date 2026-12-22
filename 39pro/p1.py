# #Convert Celsius to Fahrenheit.
# def c_to_f(celsius):
#     return (celsius * 9/5) + 32

# # Convert Celsius to Kelvin.
# def c_to_k(celsius):
#     return celsius + 273.15

# #  Convert Fahrenheit to Celsius.
# def f_to_c(fahrenheit):
#     return (fahrenheit - 32) * 5/9

# #  Convert Fahrenheit to Kelvin.
# def f_to_k(fahrenheit):
#     return (fahrenheit - 32) * 5/9 + 273.15

# #  Convert Fahrenheit to Celsius.
# def k_to_c(kelvin):
#     return (kelvin - 273.15)

# #  Convert Kelvin to Fahrenheit.
# def k_to_f(kelvin):
#     return (kelvin - 273.15) * 9/5 + 32

# celsius = float(input("Enter temperature in Celsius: "))
# fahrenheit = c_to_f(celsius)
# print(f"Temperature in Fahrenheit: {fahrenheit}")

# kelvin = c_to_k(celsius)
# print(f"Temperature in Kelvin: {kelvin}")

# fahrenheit = float(input("Enter temperature in Fahrenheit: "))
# celsius = f_to_c(fahrenheit)
# print(f"Temperature in Celsius: {celsius}")

# kelvin = f_to_k(fahrenheit)
# print(f"Temperature in Kelvin: {kelvin}")

# kelvin = float(input("Enter temperature in Kelvin: "))
# celsius = k_to_c(kelvin)
# print(f"Temperature in Celsius: {celsius}")

# fahrenheit = k_to_f(kelvin)
# print(f"Temperature in Fahrenheit: {fahrenheit}")




print("1. fahenheit -> degrees celsius")
print("2. fahenheit -> kelvin")
print("3. kelvin -> degrees celsius")
print("4. kelvin -> fahrenheit")
print("5. degrees celsius -> fahenheit") 
print("6. degrees celsius -> kelvin")


conversion=input("Enter the conversion choose (1 to 6): ")

if conversion=="1":
    fahrenheit=float(input("Enter temperature in Fahrenheit: "))
    celsius=(fahrenheit - 32) * 5/9
    print("Temperature in Celsius:",celsius)
elif conversion=="2":
    fahrenheit=float(input("Enter temperature in Fahrenheit: "))
    kelvin=(fahrenheit - 32) * 5/9 + 273.15
    print("Temperature in Kelvin:",kelvin)
elif conversion=="3":
    kelvin=float(input("Enter temperature in Kelvin: "))
    celsius=kelvin - 273.15
    print("Temperature in Celsius:",celsius)
elif conversion=="4":
    kelvin=float(input("Enter temperature in Kelvin: "))
    fahrenheit=(kelvin - 273.15) * 9/5 + 32
    print("Temperature in Fahrenheit:",fahrenheit)
elif conversion=="5":
    celsius=float(input("Enter temperature in Celsius: "))
    fahrenheit=(celsius * 9/5) + 32
    print("Temperature in Fahrenheit:",fahrenheit)
elif conversion=="6":
    celsius=float(input("Enter temperature in Celsius: "))
    kelvin=celsius + 273.15
    print("Temperature in Kelvin:",kelvin)
else:
    print("Invalid conversion.")