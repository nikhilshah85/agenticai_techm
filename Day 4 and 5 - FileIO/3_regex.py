from myimports import *
# text = "The rain in Spain was 90 degrees yesterday. today it is 75 degrees."

# # Find all occurrences of the word "degrees"
# matches = re.findall(r'\bdegrees\b', text)
# print(f"Matches found: {matches}")

# numbers =  re.findall(r'\d+', text)
# print(f"Numbers found: {numbers}")

# masked_text = re.sub(r'\d+', '@@', text)
# print(f"Masked text: {masked_text}")



# enter_emailaddress = input("Enter your email address: ")
# # Validate the email address using regex
# email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
# if re.match(email_pattern, enter_emailaddress):
#     print("Valid email address.")
# else:
#     print("Invalid email address.")

password = input("Enter your password: ")
# Validate the password using regex
# password_pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'
# if re.match(password_pattern, password):
#     print("Valid password.")
# else:
#     print("Invalid password. Password must be at least 8 characters long, contain at least one uppercase letter, one lowercase letter, one digit, and one special character.")

favNumber = input("Please enter your fav Number")
addtional = int(favNumber) + 20
print(favNumber)