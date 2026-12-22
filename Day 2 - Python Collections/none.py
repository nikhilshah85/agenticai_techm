pie = None
print(type(pie))  # Output: <class 'NoneType'>

print(pie)  # Output: None
pie = 30
print(pie)  # Output: 30

name = "Nikhil"
print(type(name))  # Output: <class 'str'>

if pie is None:
    print("Pie is None")  # Output: Pie is None
else:
    print("Pie is not None")



print("Enter the amount to withdraw:")

amount_to_withdraw = input()
amount_to_withdraw = int(amount_to_withdraw)  # Convert the input to an integer