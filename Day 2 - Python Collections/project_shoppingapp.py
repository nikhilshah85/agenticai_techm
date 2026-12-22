print("!!~~~~~~~~~ Welcome to the Shopping App ~~~~~~~!!")
products = ["Laptop", "Smartphone", "Headphones", "Camera"]
continueShopping = True

print("1. Admin")
print("2. User")

userType = input("")

if userType == "1":
    print("Welcome Admin!")
    # Admin functionalities can be added here
elif userType == "2":
    print("Welcome User!")
    # User functionalities can be added here

while continueShopping:  
    print("1. View Products")
    print("2. Add Product")
    print("3. Remove Product")
    print("4. Search Products")
    print("5. Exit")
    userChoice = input("Enter your choice: ")

    if userChoice == "1":
    # print("Viewing Products...")
    # Code to view products goes here
        for product in products:
            print(product)
    elif userChoice == "2":
        print("Please enter the product name to add:")
        productName = input()
        products.append(productName)
        print(f"Product added: {productName}")

    elif userChoice == "3":
        print("Please enter the product name to remove:")
        productName = input()
        if productName in products:
            products.remove(productName)
            print(f"Product removed: {productName}")
        else:
            print("Product not found.")
    elif userChoice == "4":
        print("Please enter the product name to search:")
        productName = input()
        if productName in products:
            print(f"Product found: {productName}")
        else:
            print("Product not found.")
    elif userChoice == "5":
        print("Thank you for using the Shopping App. Goodbye!")
        continueShopping = False
    # Code to exit goes here