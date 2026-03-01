import sys
from selenium import webdriver
from bs4 import BeautifulSoup
import time

try:
    url = sys.argv[1]
    if not url.startswith("http"):
        url = "https://" + url

    driver = webdriver.Chrome()
    driver.get(url)

    time.sleep(3)  # wait for page to load

    soup = BeautifulSoup(driver.page_source, "html.parser")

    # Title
    if soup.title:
        print(soup.title.string.strip())

    # Body Text
    print(soup.get_text())

    # Outlinks
    for link in soup.find_all("a", href=True):
        print(link["href"])

    driver.quit()

except:
    print("Enter URL or Error while fetching page")