from pydantic import BaseModel
import datetime
import uuid


class WorldResponse(BaseModel):
    
    id: uuid.UUID