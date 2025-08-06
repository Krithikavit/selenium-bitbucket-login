from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# Correct the path to point to the location of your chromedriver.exe
service = Service(r"C:\Users\krith\Desktop\Python\chromedriver.exe")  # Update this path

# Set up Chrome options
chrome_options = Options()

# Optionally, enable headless mode (if you don't need the browser window to open)
# chrome_options.add_argument("--headless")

# Start the WebDriver
driver = webdriver.Chrome(service=service, options=chrome_options)

try:
    # Navigate to the Bitbucket login page
    driver.get("https://bitbucket.org/account/signin/")
    print("Page title:", driver.title)

    # Keep the browser open for 5 minutes to display the login page
    time.sleep(300)

except Exception as e:
    print("An error occurred:", e)

finally:
    # Quit the browser after 5 minutes
    driver.quit()
