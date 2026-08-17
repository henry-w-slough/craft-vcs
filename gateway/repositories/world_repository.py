import httpx

from models.responses.world_create_response import WorldCreateResponse
from models.requests.world_create_request import WorldCreateRequest
from utility import http_client
import config


class WorldRepository:


    def __init__(self) -> None:

        self.client_connection = httpx.AsyncClient()


    async def add_world(self, world_create_request: WorldCreateRequest) -> WorldCreateResponse:

        metadata_response = await http_client.send_request(
            self.client_connection,
            "post",
            f"{config.METADATA_ADDRESS}/worlds",
            json={}
        )

        return WorldCreateResponse(
            path_presigned_urls={}
        )


    async def download_world_by_id(self) -> None:
        pass


    async def update_world_by_id(self) -> None:
        pass


    async def delete_world_by_id(self) -> None:
        pass

