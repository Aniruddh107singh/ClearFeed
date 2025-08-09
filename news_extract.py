import requests
from bs4 import BeautifulSoup

def get_content_string(url):
    if not url or not url.startswith("http"):
        raise ValueError("Invalid URL")
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, 'html.parser')
    # Simple extraction: get all <p> tags
    paragraphs = [p.get_text() for p in soup.find_all('p')]
    return '\n'.join(paragraphs)