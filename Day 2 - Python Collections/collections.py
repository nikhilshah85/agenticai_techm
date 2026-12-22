#List
#products = ["Pepsi","Iphone","Samsung","Coca Cola","Nike","Adidas","Sony","LG","Dell","HP"]
# print(products) #print all the products
# print(products[0]) #print first product
# print(products[-1]) #print last product
# print(products[3])

# print(products[1:4]) #print products from index 1 to 3

# print(products.append("Microsoft")) #add Microsoft to the end of the list
# print(products)

# newProduct = input("Enter a new product to add: ") #ask user for a new product
# products.append(newProduct) #add the new product to the list

# print(products)

# products.insert(2, "Google") #insert Google at index 2
# print(products)

# products[4] = "Coke"
# print(products) #change product at index 4 to Coke

# products.remove("Adidas") #remove Adidas from the list
# print(products)

# print(products)

# let us iterate through the list and print each product
# for p in products:
#     print("Hello " + p)
# -------------------------------------------------------------------------------------------

# 2. Tuple

# products = ("Pepsi","Iphone","Samsung","Coca Cola","Nike","Nike","Pepsi","Adidas","Sony","LG","Dell","HP")
# print(products) #print all the products

# products[3] = "Samsonite" -- will give an error because tuples are immutable


#Range

#Sets


# friends = {"John","Jane","Jack","Jill","John","Jane"} #sets do not allow duplicates
# # print(friends)

# close_friends = {"John","Jane","Jack","Jill","Bill","Bob","Tommy","Timmy","Jimmy","Johnny"}
# # print(close_friends)

# common_friends = friends.symmetric_difference(close_friends) #find the common friends between friends and close_friends

# print(common_friends) #print the common friends between friends and close_friends


# product = {
#     "name": "Pepsi",
#     "price": 1.99,
#     "quantity": 100,
#     "category": "Beverages"
# }

# print(product) #print the product dictionary
# print(product["name"]) #print the name of the product
# print(product.get("name")) #print the price of the product

# for key in product:
#     print(key, product[key]) #print the key and value of the product dictionary


# for k in product.values():
#     print(k) #print the keys of the product dictionary


# products = {
#     101: {"pId": 101, "pName": "Pepsi", "pPrice": 1.99, "pQuantity": 100, "pCategory": "Beverages"},
#     102: {"pId": 102, "pName": "Iphone", "pPrice": 999.99, "pQuantity": 50, "pCategory": "Electronics"},
#     103: {"pId": 103, "pName": "Samsung", "pPrice": 899.99, "pQuantity": 75, "pCategory": "Electronics"}
# }

# print(products[102]["pName"]) #print the name of the product with ID 102


mylist = list(range(2,8,2)) #create a list of numbers from 2 to 8 with a step of 2
print(mylist) #print the list of numbers


