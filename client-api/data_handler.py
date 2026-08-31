import os


class DataHandler:


    def __init__(self) -> None:
        pass


    def initialize_world(self, root_dir: str) -> None:

        for path in os.walk(root_dir):
            print(path)
        