from selenium import webdriver
from selenium.webdriver import Chrome
import undetected_chromedriver as uc
from selenium.webdriver.chrome.options import Options
import time

# Setup
#opts = uc.ChromeOptions()
options = Options()
options.add_argument("--headless")  # Optional
#opts.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("start-maximized")
options.add_argument("user-agent=Mozilla/5.0")
#driver = uc.Chrome(options=opts)
driver = webdriver.Chrome(options=options)
# Open product page
url = "https://www.amazon.com/dp/B07GCKQD77"
driver.get(url)
time.sleep(15)  # Wait for page to load

# Try to locate video element
video_tags = driver.find_elements("tag name", "video")

for i, video in enumerate(video_tags):
    video_url = video.get_attribute("src")
    if video_url:
        print(f"Video {i+1} URL: {video_url}")
        # Now you can use requests to download it (again, only if authorized)

driver.quit()
