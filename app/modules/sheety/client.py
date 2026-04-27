# Config
from app.core.config import settings
from app.core.http import HTTPClient
class SheetyClient:
    def __init__(self, http):
        self.http= http
        self.base_url = settings.sheety.BASE_URL
        self.bearer_token = settings.sheety.BEARER_TOKEN
        self.project_id = settings.sheety.PROJECT_ID
        self.sheet_name = settings.sheety.SHEET_NAME
        self.tab_name = settings.sheety.TAB_NAME
    # Base Request Method
    async def _request(self, method: str, endpoint: str, **kwargs):
        headers = kwargs.pop("headers", {})
        headers["Authorization"] = f"Bearer {self.bearer_token}"
        url = f"{self.base_url}{self.project_id}/{self.sheet_name}/{self.tab_name}"
        response = await self.http.request(
            method,
            url,
            headers=headers,
            **kwargs
        )
        try:
            response.raise_for_status()
        except Exception as e:
            print(f"API error: {e}")
            print(await response.text())
            raise
        return response.json()
    # Endpoints
    # 1. GET Rows
    async def get_rows(self):
        endpoint = ""
        return await self._request("GET", endpoint)
    # 2. POST Rows
    async def add_row(self, **kwargs):
        endpoint = ""
        row = kwargs.get("row")
        body ={
            "sheet1": row
        }
        return await self._request("POST", endpoint, json=body)
    # Can be added easily by use case with this architecture
    # 3. PUT ROWS
    # 4. DELETE ROWS