from models.responses.world_create_response import WorldCreateResponse
from models.world import World

import uuid
import aioboto3
from botocore.config import Config

import config


class WorldStorageRepository:


    def __init__(self) -> None:

        self.s3_session = aioboto3.Session()

        self.s3_arguments = {
            "endpoint_url": config.CLOUD_ENDPOINT_URL,
            "aws_access_key_id": config.CLOUD_ACCESS_KEY_ID,
            "aws_secret_access_key": config.CLOUD_SECRET_ACCESS_KEY,
            "config": Config(signature_version="s3v4", s3={"addressing_style": "path"}),
        }


    async def add_world(self, id: uuid.UUID, world: World) -> WorldCreateResponse:

        presigned_urls = {}

        async with self.s3_session.client("s3", **self.s3_arguments) as client: #type: ignore

            for path in world.file_paths:
                presigned_urls[path] = await client.generate_presigned_url("put_object", Params={"Bucket": config.CLOUD_BUCKET_NAME, "Key": f"worlds/{id}/{path}"}, ExpiresIn=600)

            return WorldCreateResponse(
                presigned_urls=presigned_urls
            )


    async def delete_world_by_id(self, id: uuid.UUID) -> None:

        object_keys = []

        async with self.s3_session.client("s3", **self.s3_arguments) as client: #type: ignore

            await client.delete_objects(
                Bucket=f"{config.CLOUD_BUCKET_NAME}/{id}",
                Delete={
                    "Objects": object_keys,
                    "Quiet": True
                },
            )