#the api is truly just a test. This is not the real api, which will most likely be made in Java
#after the backend is complete.

import asyncio
import aiofiles
import uuid
import os
from pathlib import Path

import httpx
from typing import Callable, AsyncGenerator


backend_address = "http://localhost:8060"


async def send_request(connection: httpx.AsyncClient, method: str, url: str, *args, **kwargs) -> httpx.Response:

    response = await connection.request(method, url, *args, **kwargs)
    response.raise_for_status()

    return response


async def file_to_chunks(path, chunk_size=8 * 1024 * 1024) -> AsyncGenerator[bytes, None]:
    async with aiofiles.open(path, "rb") as f:
        while chunk := await f.read(chunk_size):
            yield chunk


async def main():

    client = httpx.AsyncClient(timeout=100)
    
    while True:

        action = input("> ").lower()

        if action == "add":

            world_root_dir = input("world to send: ")
            root = Path(world_root_dir)
            paths = [
                path.relative_to(root).as_posix()
                for path in root.rglob("*")
                if path.is_file()
            ]

            gateway_response = await send_request(
                client, 
                "post", 
                f"{backend_address}/worlds", 
                json={"file_paths": paths}
            )

            for path, url in gateway_response.json()["presigned_urls"].items():
                
                



if __name__ == "__main__":
    asyncio.run(main())




