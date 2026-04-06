import requests
from bs4 import BeautifulSoup

url = "https://www.amazon.com/s?k=phone"

headers = {
 "User-Agent": "Mozilla/5.0"
}

html = requests.get(url, headers=headers).text
soup = BeautifulSoup(html, "html.parser")

for a in soup.select("a.a-link-normal.s-no-outline"):
    link = "https://www.amazon.com" + a.get("href")
    print(link)
