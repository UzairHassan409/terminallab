from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

driver.get("https://www.wikipedia.org")

if driver.title == "Wikipedia":
    print("Page opened successfully! Title validated.")
else:
    print(f"Title validation failed! Found title: {driver.title}")

driver.quit()
