import time
import selenium.webdriver as webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
import scrape

class SendData:
    def __init__(self):
        self.scrape = scrape.Scrape()
        self.scrape.prices()
        self.scrape.addresses()
        self.scrape.links()

        self._idx = 0  # set an index to track current row

    def _has_more(self):
        return self._idx < len(self.scrape.home_address)

    def _current_triplet(self):
        # assumes lists are same length; guard as needed
        return (
            self.scrape.home_address[self._idx],
            self.scrape.sale_price[self._idx],
            self.scrape.home_links[self._idx],
        )

    def run(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        driver = webdriver.Chrome(options=chrome_options)

        while self._has_more():
            driver.get("https://forms.gle/JohB7NEk7MfyRmFB8")
            time.sleep(1)

            address, price, link = self._current_triplet()

            try:
                adr_ask = driver.find_element(By.XPATH, '/html/body/div/div[2]/form/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
                price_ask = driver.find_element(By.XPATH, "/html/body/div/div[2]/form/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input")
                link_ask = driver.find_element(By.XPATH, "/html/body/div/div[2]/form/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input")

                adr_ask.clear(); adr_ask.send_keys(str(address))
                price_ask.clear(); price_ask.send_keys(str(price))
                link_ask.clear(); link_ask.send_keys(str(link))

                submit_button = driver.find_element(By.XPATH, "/html/body/div/div[2]/form/div[2]/div/div[3]/div[1]/div[1]/div")
                submit_button.click()
            except NoSuchElementException:
                print("One or more elements not found; stopping.")
                break

            # Wait for confirmation and click "Submit another response"
            time.sleep(1)
            try:
                another_btn = driver.find_element(By.XPATH, "/html/body/div[1]/div[2]/div[1]/div/div[4]/a")
                another_btn.click()
            except NoSuchElementException:
                # If not present, you can navigate back or break
                pass

            # Advance to next row only after submission cycle completes
            self._idx += 1

        driver.quit()
        print("Done!")
