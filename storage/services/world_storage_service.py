from repositories.world_storage_repository import WorldStorageRepository
from models.requests.world_create_request import WorldCreateRequest
from models.responses.world_create_response import WorldCreateResponse
from models.world import World

import uuid


class WorldStorageService:


    def __init__(self, world_storage_repository: WorldStorageRepository) -> None:
        
        self.world_storage_repository = world_storage_repository


    async def add_world(self, id: uuid.UUID, world_create_request: WorldCreateRequest) -> WorldCreateResponse:
        return await self.world_storage_repository.add_world(id, World(file_paths=world_create_request.file_paths))
    

    async def delete_world_by_id(self, id: uuid.UUID) -> None:
        await self.world_storage_repository.delete_world_by_id(id)