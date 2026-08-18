from pydantic import BaseModel


class World(BaseModel):

    file_paths: dict[str, str]