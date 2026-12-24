import logging

logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s', filename='app.log', filemode='a')


logging.info('This is an info message')

favNumber = input("What is your favorite number? ")
if favNumber.isdigit():
    logging.debug(f'User entered a valid number: {favNumber}')
    if int(favNumber) < 0:
        logging.warning(f'User entered a negative number: {favNumber}')
    else:
        logging.info(f'User entered a positive number: {favNumber}')
else:
    logging.error('User entered an invalid input')
