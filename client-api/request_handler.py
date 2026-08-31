import httpx


class RequestHandler:


    def __init__(self) -> None:
        self.client = httpx.Client()


    def send_request(self, method: str, url: str, headers: dict[str, str]) -> httpx.Response:

        try:
            response = self.client.request(
                method,
                url,
                headers=headers
            )
            response.raise_for_status()
            return response
        
        except httpx.HTTPStatusError as e:
            print(f"HTTP exception occurred! Code: {e.response.status_code}")
            print(f"Message: {e.response.text}")
            raise
