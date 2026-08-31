from data_handler import DataHandler
from request_handler import RequestHandler
import config


data_handler = DataHandler()
request_handler = RequestHandler()


while True:


    action = input("> ")


    if action == "quit":
        break


    if action == "add":
        
        data_handler.initialize_world(input("Root directory: "))



