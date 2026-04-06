from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import csv


options = Options()
#options.add_argument("--headless") 
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("start-maximized")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("user-agent=Mozilla/5.0")
driver = webdriver.Chrome(options=options)

# Your Amazon affiliate tag
affiliate_tag = "rifadahmmed3-20"


input_file = "input_links.csv"
output_file = "output_results.csv"
results = []

with open(input_file, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        url = row["url"].strip()

        
        if "tag=" not in url:
            if "?" in url:
                url += f"&tag={affiliate_tag}"
            else:
                url += f"?tag={affiliate_tag}"

        print(f"Fetching: {url}")
        driver.get(url)
        time.sleep(3) 

       
        try:
            title = driver.find_element(By.ID, "productTitle").text.strip()
        except:
            title = "Title not found"
        
      
        try:
            aprice = driver.find_element(By.CLASS_NAME, "a-price-whole").text.strip()
            try:
                wprice = driver.find_element(By.CLASS_NAME, "a-price-fraction").text.strip()
                price = "$" + aprice + "." + wprice
            except:
                price = "$" + aprice + ".00"
        except:
            price = "Price not found"

        
        try:
            image = driver.find_element(By.ID, "landingImage").get_attribute("src")
        except:
            image = "Image not found"

        
        results.append({
            "Title": title,
            "Price": price,
            "Image URL": image,
            "Affiliate URL": url
        })

driver.quit()


with open(output_file, "w", newline='', encoding='utf-8') as csvfile:
    fieldnames = ["Title", "Price", "Image URL", "Affiliate URL"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print(f"\n Finished. Results saved to {output_file}")
