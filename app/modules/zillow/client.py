# Config
from app.core.config import settings
import re
# Waiting classes
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# Selection Classes
from selenium.webdriver.common.by import By
# Keyboard
from selenium.webdriver.common.keys import Keys
# print(settings.as_dict()

class ZillowClient:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = settings.zillow.BASE_URL
        self.wait = WebDriverWait(self.driver, 10)
    def grab_prices(self):
        self.driver.get(self.base_url)
        # Search Results List
        landing_page = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "List-c11n-8-84-3-photo-cards"))
        )
        property_cards = landing_page.find_elements(By.CLASS_NAME, "StyledCard-c11n-8-84")
        property_cards_list = []
        # Formatted Search results dicts in a list
        for property_card in property_cards:
            property_card_link = property_card.find_element(By.CLASS_NAME, "StyledPropertyCardDataArea-anchor").get_attribute("href")
            property_card_price = property_card.find_element(By.CLASS_NAME, "PropertyCardWrapper__StyledPriceLine").text
            property_card_address = property_card.find_element(By.CSS_SELECTOR, "address[data-test='property-card-addr']").text
            new_item ={
                "address": property_card_address,
                "price": property_card_price,
                "link": property_card_link,
            }
            property_cards_list.append(new_item)
        return property_cards_list





