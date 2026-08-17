from repositories.world_repository import WorldRepository
from models.responses.world_create_response import WorldCreateResponse
from models.requests.world_create_request import WorldCreateRequest

class WorldService:


    def __init__(self, world_repository: WorldRepository) -> None:

        self.world_repository = world_repository


    async def add_world(self, world_create_request: WorldCreateRequest) -> WorldCreateResponse:
        return await self.world_repository.add_world(world_create_request)


    async def download_world_by_id(self) -> None:
        return await self.world_repository.download_world_by_id()


    async def update_world_by_id(self) -> None:
        return await self.world_repository.update_world_by_id()


    async def delete_world_by_id(self) -> None:
        return await self.world_repository.delete_world_by_id()
