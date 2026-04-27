
class ListingSyncService:
    def __init__(self, zillow_service, sheety_service):
        self.zillow = zillow_service
        self.sheety = sheety_service
    async def run(self):
        listings = self.zillow.run()
        print(listings)
        if not listings:
            print("No listings found.")
            return
        await self.sheety.send_data(listings)