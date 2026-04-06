from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# Amazon Associate tag
affiliate_tag = "rifadahmmed3-20"


def add_affiliate_tag(url, tag):
    if "/dp/" in url:
        product_id = url.split("/dp/")[1].split("/")[0]
        return f"https://www.amazon.com/dp/{product_id}?tag={tag}"
    return url


def get_amazon_product_links(search_term, max_pages=5):
    options = Options()
    #options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("start-maximized")
    options.add_argument("user-agent=Mozilla/5.0")

    driver = webdriver.Chrome(options=options)

    all_links = []

    for page in range(1, max_pages + 1):
        url = f"https://www.amazon.com/s?k={search_term}&page={page}"
        print(f"Fetching page {page}: {url}")
        driver.get(url)
        time.sleep(3)

        product_elements = driver.find_elements(By.CSS_SELECTOR, "a.a-link-normal.s-no-outline")
        
        for elem in product_elements:
            href = elem.get_attribute("href")
            if href and "/dp/" in href:
                aff_link = add_affiliate_tag(href, affiliate_tag)
                all_links.append(aff_link)

    driver.quit()
    return list(set(all_links))


if __name__ == "__main__":
    product_catagory = input("Enter product name: ")
    product_page = int(input("Enter page number to scrap: "))
    links = get_amazon_product_links(product_catagory, max_pages=product_page)
    print("\n Found Product Links:")
    for link in links:
        print(link)
        with open("amazon_links.txt", "a") as file:
            file.write(link + "\n")

print("\n\n\n")
print("All product link scrap succesfully")
