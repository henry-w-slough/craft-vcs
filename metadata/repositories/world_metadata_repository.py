import aiosqlite
import uuid
import datetime

from models.world import World
from repositories.repository_base import RepositoryBase
from exceptions.world_not_found_exception import WorldNotFoundException


class WorldMetadataRepository(RepositoryBase):


    def __init__(self) -> None:
        
        self.db_conn_path = "metadata.db"


    async def initialize_database(self) -> None:

        async with aiosqlite.connect(self.db_conn_path) as db:

            await db.execute("""
                CREATE TABLE IF NOT EXISTS worlds (
                    id TEXT PRIMARY KEY
                )
            """)

            await db.commit()
    

    async def add_world(self, world: World) -> World:

        async with aiosqlite.connect(self.db_conn_path) as db:

            await db.execute(
                "INSERT INTO worlds (id) VALUES (?)",
                (str(world.id),)
            )
            await db.commit()

        return world
    

    async def delete_world_by_id(self, id: uuid.UUID) -> None:

        async with aiosqlite.connect(self.db_conn_path) as db:
            
            sql_result = await db.execute(
                "DELETE FROM worlds WHERE id = ?",
                (str(id),)
            )

            #if the id given does not exist within the database
            if sql_result.rowcount == 0:
                raise WorldNotFoundException
            
            await db.commit()



