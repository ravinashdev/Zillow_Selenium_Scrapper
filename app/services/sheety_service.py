from app.modules.sheety.client import SheetyClient

class SheetyService:
    def __init__(self, http):
        self.client = SheetyClient(http)

    async def send_data(self, listings: list):
        for listing in listings:
            await self.client.add_row(row=listing)