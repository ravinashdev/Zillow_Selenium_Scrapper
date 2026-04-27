from app.core.driver import get_mozilla_driver
from app.core.http import HTTPClient
from app.services.zillow_service import ZillowService
from app.services.sheety_service import SheetyService
from app.services.listing_sync_service import ListingSyncService
import asyncio

async def main():
    mozilla_driver = get_mozilla_driver()
    http = HTTPClient()
    try:
        zillow_service = ZillowService(mozilla_driver)
        sheety_service = SheetyService(http)
        sync_service = ListingSyncService(
            zillow_service,
            sheety_service
        )
        await sync_service.run()
    finally:
        mozilla_driver.quit()
        await http.close()
if __name__ == "__main__":
    asyncio.run(main())