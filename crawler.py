import requests
from bs4 import BeautifulSoup
from pathlib import Path

SITE = "https://sdk.upmem.com/2025.1.0/"

def save(relative_url: str, test: str):
    path = "sdk"/relative_url
    
    



def run():
    future_url: list[str] = [""]
    downloaded: set[str] = set()
    while len(future_url) > 0:
        relative_url = future_url.pop(0)
        url = SITE + relative_url
        downloaded.add(relative_url)
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        new_urls = [str(tag.get('href')) for tag in soup.find_all('a') if not str(tag.get('href')).startswith("http")]
        new_urls_without_hash = [new_url.split('#')[0] for new_url in new_urls]
        print(new_urls_without_hash)
        

if __name__ == "__main__":
    run()

