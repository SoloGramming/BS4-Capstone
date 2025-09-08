import requests
from bs4 import BeautifulSoup

class Scrape:
    def __init__(self):
        # Get the dummy website and scrape everything from it using beautiful soup
        self.url = "https://appbrewery.github.io/Zillow-Clone/"
        self.soup = BeautifulSoup(requests.get(self.url).text, "html.parser")
        # Assign attributes to init, communicates intent, makes the object's shape predictable to tools and readers
        self.priced = []
        self.addressed = []
        self.linked = []
        self.sale_price = []
        self.home_address = []
        self.home_links = []


    def prices(self):
        # Use soup and select the element to get housing prices
        self.priced = [el.get_text(strip=True) for el in self.soup.select("[data-test='property-card-price']")]

        # Create a new list to hold the prices
        self.sale_price = []

        # Loop through each item in prices and remove certain characters
        for price in self.priced:
            # print(price)
            extracted_text = price
            chars_to_remove = "+/mo + 1bd"
            cleaned_text = extracted_text.rstrip(chars_to_remove)
            self.sale_price.append(cleaned_text)

        return self.sale_price



    def addresses(self):
        # Scrape the addresses
        self.addressed = [el.get_text(strip=True) for el in self.soup.select("[data-test='property-card-addr']")]

        # Create a new list to hold the addresses
        self.home_address = []

        # Loop through each address and add it to the new list
        for address in self.addressed:
            self.home_address.append(address)

        return self.home_address

    def links(self):
        # Scrape the links to addresses
        self.linked = [el.get("href") for el in self.soup.select("[data-test='property-card-link']")]

        # Create a new list to hold the links
        self.home_links = []

        # Loop through each link and add it to the new list
        for link in self.linked:
            self.home_links.append(link)

        return self.home_links






