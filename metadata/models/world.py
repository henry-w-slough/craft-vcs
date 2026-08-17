import datetime
import uuid

class World:

    def __init__(self, id: uuid.UUID | None = None) -> None:
            
        #null check in case of request pass in addition
        self.id: uuid.UUID = id if id is not None else uuid.uuid4()
