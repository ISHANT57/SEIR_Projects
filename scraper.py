# Write a python program that takes a URL on the command line, fetches the page, and outputs (one per line)
# Page Title (without any HTML tags)
# Page Body (just the text, without any html tags)
# All the URLs that the page points/links to

import sys
import requests
from bs4 import BeautifulSoup


url=sys.argv[1]

def page_info(url):
    try:
        headers={
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url,headers=headers)
        response.raise_for_status()
        return response.text

    except Exception as e:
        print("Error fetching page:", e)
        return None
    
def page_title(soup):
    if soup.title:
        return soup.title.string.strip()
    return "No title found"

def page_body(soup):
    body_text = []
    for p in soup.find_all("p"):
        text = p.get_text().strip()
        if text:
            body_text.append(text)
    return "\n".join(body_text)

def page_links(soup):
    links = set()
    for a in soup.find_all('a'):
        href = a.get('href')
        if href and (href.startswith('https://') or href.startswith('http://')):
            links.add(href)
    return links

html=page_info(url)
if html:
    soup = BeautifulSoup(html,'html.parser')
    print("\n")
    print("Page Title:", page_title(soup))
    print("\n")
    print("Page Body(text only): \n", page_body(soup))
    print("\n")
    print("Page Links:")
    for link in page_links(soup):
        print(link)
    print(len(page_links(soup)), "links found.")
