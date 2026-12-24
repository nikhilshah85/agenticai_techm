# this is a custom exception class
class InsufficientStockError(Exception):
    pass

def purchase(qty, available):
    if qty <= 0:
        raise ValueError("Quantity must be positive")
    if qty > available:
        raise InsufficientStockError("Not enough stock")
    return available - qty

try:
    print(purchase(-8, 15))
except InsufficientStockError as error:
    print(error)
except ValueError as error:
    print(error)
finally: #this is a neurtal block will always execute in the end, in the above, 
        #either try is successfull or except is success
        #we will always want some line of code to execute in the end, finally is used
        #finally is the place where we do activities like
        #close a database connection, close an open file, push the messages to log, save cookie etc...
        #logout the user et..
    print("Thank you for shopping")

