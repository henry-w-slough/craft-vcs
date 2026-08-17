import uuid

from models.world import World
from repositories.world_metadata_repository import WorldMetadataRepository


class WorldMetadataService:


    def __init__(self, world_metadata_repository: WorldMetadataRepository):
        
        self.world_metadata_repository = world_metadata_repository


    async def add_world(self) -> World:

        return await self.world_metadata_repository.add_world(World())


    async def delete_world_by_id(self, id: uuid.UUID) -> None:
        await self.world_metadata_repository.delete_world_by_id(id)
