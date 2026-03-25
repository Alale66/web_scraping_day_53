from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

Zillow_URL = "https://appbrewery.github.io/Zillow-Clone/"
Form_URL = "https://docs.google.com/forms/d/1Ep2ecEdSmxIag63bukHKidZU-n1CTq28KafW5XovjMQ/edit"

response = requests.get(Zillow_URL)
zillow_web_page = BeautifulSoup(response.content, "html.parser")

listings = zillow_web_page.find_all(name="li", class_="ListItem-c11n-8-84-3-StyledListCardWrapper")
print(len(listings))
address_lst = []
price_lst = []
link_lst = []
for listing in listings:
    address_lst.append(listing.address.text.strip().replace("|", ""))
    price_lst.append(listing.span.text.split("+")[0])
    link_lst.append(listing.a['href'])
print(address_lst)
print(price_lst)
print(link_lst)

Chrome_option = webdriver.ChromeOptions()
Chrome_option.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=Chrome_option)
driver.get(Form_URL)

wait = WebDriverWait(driver, 2)
for i in range(0, len(listings)):
    try:
        address_input = wait.until(EC.element_to_be_clickable(
            (By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')))
        address_input.clear()
        address_input.send_keys(address_lst[i])

        price_input = wait.until(EC.element_to_be_clickable(
            (By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')))
        price_input.clear()
        price_input.send_keys(price_lst[i])

        link_input = wait.until(EC.element_to_be_clickable(
            (By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')))
        link_input.clear()
        link_input.send_keys(link_lst[i])

        submit_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span')))
        submit_btn.click()

        #   submit another response ...
        (wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/div[4]/a')))).click()

    except NoSuchElementException:
        print("Filling the form failed")
