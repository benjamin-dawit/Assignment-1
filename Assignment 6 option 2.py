# Convert user input into an integer 
value = int(input("What is the temperature in Fahrenheit? "))

# Convert the temperature from Fahrenheit to Celsius using the formula: celsius = (fahrenheit - 32) * 5 / 9
celsius = (value - 32) * 5 / 9
print(f"{value} Degrees Fahrenheit is equal to {celsius} Degrees Celsius.")