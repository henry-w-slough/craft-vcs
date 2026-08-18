from pydantic import BaseModel


class WorldCreateResponse(BaseModel):

    presigned_urls: dict[str, str]