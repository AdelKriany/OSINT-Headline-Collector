import requests
from bs4 import BeautifulSoup

url="https://thehackernews.com"

header={
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'

}
response = requests.get(url, headers=header)

print (f"Status code: {response.status_code}")

soup=BeautifulSoup(response.content, 'html.parser')





headlines =soup.find_all('h2')

for headline in headlines:

    print (f"\nHeadline: {headline.get_text(strip=True)}\n")