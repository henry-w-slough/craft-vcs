import httpx


async def send_request(connection: httpx.AsyncClient, method: str, url: str, *args, **kwargs) -> httpx.Response:

    response = await connection.request(
        method,
        url,
        *args,
        **kwargs
    )

    response.raise_for_status()

    return response

        
        
