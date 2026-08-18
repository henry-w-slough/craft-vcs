import httpx

from models.responses.world_create_response import WorldCreateResponse
from models.world import World
from utility import http_client
import config


class WorldRepository:


    def __init__(self) -> None:

        self.client_connection = httpx.AsyncClient()


    async def add_world(self, world: World) -> WorldCreateResponse:

        metadata_response = await http_client.send_request(
            self.client_connection,
            "post",
            f"{config.METADATA_ADDRESS}/worlds",
        )

        world_metadata = metadata_response.json()

        storage_response = await http_client.send_request(
            self.client_connection,
            "post",
            f"{config.STORAGE_ADDRESS}/worlds/{world_metadata["id"]}",
            json={"file_paths": world.file_paths}
        )

        return WorldCreateResponse(
            presigned_urls=storage_response.json()["presigned_urls"]
        )


    async def download_world_by_id(self) -> None:
        pass


    async def update_world_by_id(self) -> None:
        pass


    async def delete_world_by_id(self) -> None:
        pass

