from app.modules.zillow.client import ZillowClient

class ZillowService:
    def __init__(self, http):
        self.client = ZillowClient(http)

    def run(self):
        listings = self.client.grab_prices()
        return listings