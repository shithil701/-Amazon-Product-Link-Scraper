import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# === Configuration ===
affiliate_tag = "rifadahmmed3-20"
keywords = ["cotton t-shirt", "men's jeans", "kids clothing"]
output_file = "amazon_links.txt"
max_page_limit = 3  # Maximum pages to try (Amazon may block after too many)

# === Helper Functions ===
def add_affiliate_tag(url, tag):
    if "/dp/" in url:
        product_id = url.split("/dp/")[1].split("/")[0]
        return f"https://www.amazon.com/dp/{product_id}?tag={tag}"
    return url

def load_existing_links(filepath):
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            return set(line.strip() for line in f)
    return set()

def save_new_links(links, filepath):
    with open(filepath, "a") as f:
        for link in links:
            f.write(link + "\n")
    print(f"✅ Saved {len(links)} new links to '{filepath}'.")

def get_all_product_links(keyword, max_pages=50):
    options = Options()
    #options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("user-agent=Mozilla/5.0")

    driver = webdriver.Chrome(options=options)
    all_links = set()

    for page in range(1, max_pages + 1):
        url = f"https://www.amazon.com/s?k={keyword}&page={page}"
        print(f"🔍 Scraping page {page} for '{keyword}'")
        driver.get(url)
        time.sleep(4)

        results = driver.find_elements(By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
        if not results:
            print(f"🛑 No results found on page {page}. Stopping.")
            break

        for item in results:
            try:
                link = item.find_element(By.CSS_SELECTOR, "h2 a").get_attribute("href")
                if "/dp/" in link:
                    aff_link = add_affiliate_tag(link, affiliate_tag)
                    all_links.add(aff_link)
                    print(aff_link)
            except:
                continue

    driver.quit()
    return list(all_links)

# === Main Script ===
def main():
    all_links = set()
    for keyword in keywords:
        print(f"\n📦 Searching for: {keyword}")
        links = get_all_product_links(keyword, max_pages=max_page_limit)
        all_links.update(links)
        print(links)

    print(f"\n🔗 Total unique links collected: {len(all_links)}")
    save_new_links(all_links, output_file)

if __name__ == "__main__":
    main()
