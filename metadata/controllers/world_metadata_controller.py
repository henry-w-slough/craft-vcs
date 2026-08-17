import fastapi
import uuid

from services.world_metadata_service import WorldMetadataService
from models.world_response import WorldResponse

class WorldMetadataController():


    def __init__(self, app: fastapi.FastAPI, world_metadata_service: WorldMetadataService) -> None:
        
        self.world_metadata_service = world_metadata_service

        app.post("/worlds", status_code=201)(self.add_world)
        app.delete("/worlds/{id}", status_code=204)(self.delete_world_by_id)


    async def add_world(self) -> WorldResponse:
        
        added_world = await self.world_metadata_service.add_world()

        return WorldResponse(
            id = added_world.id
        )

    
    async def delete_world_by_id(self, id: uuid.UUID) -> None:
        await self.world_metadata_service.delete_world_by_id(id)